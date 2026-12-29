
import os, uuid, hashlib, csv, io
from datetime import date, datetime, timezone
from decimal import Decimal
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.core.database import get_db
from app.core.security import hash_password, verify_password, create_access_token, get_current_user
from app.core.config import settings
from app.api.deps import tenant_context, require_role
from app.models.entities import *
from app.schemas.core import *

router = APIRouter()

def audit(db, org_id, user_id, entity, entity_id, action, details=None):
    db.add(AuditEvent(organisation_id=org_id, actor_user_id=user_id, entity_type=entity,
                      entity_id=entity_id, action=action, details=details or {}))

def invoice_dict(inv, buyer=None):
    paid = float(inv.amount_paid or 0)
    total = float(inv.total_amount or 0)
    return {"id":inv.id,"buyer_id":inv.buyer_id,"buyer_name":buyer.name if buyer else None,
            "invoice_number":inv.invoice_number,"invoice_date":inv.invoice_date.isoformat(),
            "due_date":inv.due_date.isoformat(),"currency":inv.currency,
            "subtotal":float(inv.subtotal),"tax_amount":float(inv.tax_amount),
            "total_amount":total,"amount_paid":paid,"balance":round(total-paid,2),
            "evidence_status":inv.evidence_status,"acceptance_status":inv.acceptance_status,
            "status":"paid" if total-paid <= 0 else ("overdue" if inv.due_date < date.today() else "open"),
            "notes":inv.notes}

@router.get("/health")
def health(): return {"status":"ok","service":"cleardues-api"}

@router.post("/auth/register")
def register(payload: RegisterIn, db: Session=Depends(get_db)):
    if db.query(User).filter_by(email=payload.email.lower()).first():
        raise HTTPException(409, "Email already registered")
    user=User(email=payload.email.lower(),full_name=payload.full_name,password_hash=hash_password(payload.password))
    org=Organisation(name=payload.organisation_name)
    db.add_all([user,org]); db.flush()
    db.add(Membership(user_id=user.id,organisation_id=org.id,role="owner"))
    db.commit()
    return {"access_token":create_access_token(user.id),"token_type":"bearer","user":{"id":user.id,"email":user.email,"full_name":user.full_name},"organisation":{"id":org.id,"name":org.name}}

@router.post("/auth/login")
def login(payload: LoginIn, db: Session=Depends(get_db)):
    user=db.query(User).filter_by(email=payload.email.lower()).first()
    if not user or not verify_password(payload.password,user.password_hash):
        raise HTTPException(401,"Incorrect email or password")
    memberships=db.query(Membership).filter_by(user_id=user.id,is_active=True).all()
    orgs=[{"id":m.organisation_id,"role":m.role,"name":db.query(Organisation).filter_by(id=m.organisation_id).first().name} for m in memberships]
    return {"access_token":create_access_token(user.id),"token_type":"bearer","user":{"id":user.id,"email":user.email,"full_name":user.full_name},"organisations":orgs}

@router.get("/auth/me")
def me(user=Depends(get_current_user), db: Session=Depends(get_db)):
    memberships=db.query(Membership).filter_by(user_id=user.id,is_active=True).all()
    return {"id":user.id,"email":user.email,"full_name":user.full_name,
            "organisations":[{"id":m.organisation_id,"role":m.role,"name":db.query(Organisation).filter_by(id=m.organisation_id).first().name} for m in memberships]}

@router.get("/buyers")
def list_buyers(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    return [{"id":b.id,"name":b.name,"gstin":b.gstin,"email":b.email,"phone":b.phone} for b in db.query(Buyer).filter_by(organisation_id=org).order_by(Buyer.name).all()]

@router.post("/buyers")
def create_buyer(payload: BuyerIn, ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    b=Buyer(organisation_id=org,**payload.model_dump()); db.add(b); db.flush()
    audit(db,org,ctx["user"].id,"buyer",b.id,"created"); db.commit()
    return {"id":b.id,"name":b.name,"gstin":b.gstin,"email":b.email,"phone":b.phone}

@router.get("/invoices")
def list_invoices(q: str|None=None, ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    query=db.query(Invoice).filter_by(organisation_id=org)
    if q: query=query.filter(Invoice.invoice_number.ilike(f"%{q}%"))
    return [invoice_dict(i,db.query(Buyer).filter_by(id=i.buyer_id,organisation_id=org).first()) for i in query.order_by(Invoice.created_at.desc()).all()]

@router.post("/invoices")
def create_invoice(payload: InvoiceIn, ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    if not db.query(Buyer).filter_by(id=payload.buyer_id,organisation_id=org).first():
        raise HTTPException(404,"Buyer not found")
    if db.query(Invoice).filter_by(organisation_id=org,invoice_number=payload.invoice_number).first():
        raise HTTPException(409,"Invoice number already exists")
    inv=Invoice(organisation_id=org,**payload.model_dump())
    db.add(inv); db.flush(); audit(db,org,ctx["user"].id,"invoice",inv.id,"created")
    db.commit(); return invoice_dict(inv)

@router.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: str, ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    inv=db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first()
    if not inv: raise HTTPException(404,"Invoice not found")
    buyer=db.query(Buyer).filter_by(id=inv.buyer_id,organisation_id=org).first()
    docs=db.query(Document).filter_by(invoice_id=inv.id,organisation_id=org).all()
    checks=db.query(EvidenceCheck).filter_by(invoice_id=inv.id,organisation_id=org).all()
    return {**invoice_dict(inv,buyer),"documents":[{"id":d.id,"filename":d.filename,"document_type":d.document_type} for d in docs],
            "evidence_checks":[{"id":c.id,"check_type":c.check_type,"result":c.result,"details":c.details,"reviewed":c.reviewed} for c in checks]}

@router.post("/invoices/import")
async def import_invoices(file: UploadFile=File(...), ctx=Depends(tenant_context)):
    if not file.filename.lower().endswith(".csv"): raise HTTPException(400,"Upload a CSV file")
    raw=await file.read()
    if len(raw)>5*1024*1024: raise HTTPException(413,"CSV exceeds 5 MB")
    db,org=ctx["db"],ctx["organisation_id"]
    reader=csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    created, errors=0,[]
    for line,row in enumerate(reader,start=2):
        try:
            buyer=db.query(Buyer).filter_by(organisation_id=org,name=row["buyer_name"].strip()).first()
            if not buyer: raise ValueError("Buyer not found; create buyer first")
            inv=Invoice(organisation_id=org,buyer_id=buyer.id,invoice_number=row["invoice_number"].strip(),
                invoice_date=date.fromisoformat(row["invoice_date"]),due_date=date.fromisoformat(row["due_date"]),
                subtotal=Decimal(row["subtotal"]),tax_amount=Decimal(row.get("tax_amount") or "0"),
                total_amount=Decimal(row["total_amount"]),currency=row.get("currency") or "INR")
            db.add(inv); db.flush(); created+=1
        except Exception as exc: errors.append({"line":line,"error":str(exc)})
    db.commit()
    return {"created":created,"errors":errors}

@router.post("/invoices/{invoice_id}/acceptance")
def acceptance(invoice_id: str,payload: AcceptanceIn,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    inv=db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first()
    if not inv: raise HTTPException(404,"Invoice not found")
    allowed={"submitted","acknowledged","query","accepted","partially_accepted","disputed"}
    if payload.event_type not in allowed: raise HTTPException(400,"Invalid acceptance event")
    inv.acceptance_status=payload.event_type
    event=AcceptanceEvent(organisation_id=org,invoice_id=inv.id,event_type=payload.event_type,note=payload.note,actor_user_id=ctx["user"].id)
    db.add(event); audit(db,org,ctx["user"].id,"invoice",inv.id,"acceptance_"+payload.event_type)
    db.commit(); return {"success":True,"event_type":payload.event_type}

@router.post("/invoices/{invoice_id}/documents")
def attach_document(invoice_id: str,document_id: str,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    inv=db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first()
    doc=db.query(Document).filter_by(id=document_id,organisation_id=org).first()
    if not inv or not doc: raise HTTPException(404,"Invoice or document not found")
    doc.invoice_id=inv.id; db.commit()
    return {"success":True}

@router.post("/documents/upload")
async def upload_document(file: UploadFile=File(...),document_type: str="other",invoice_id: str|None=None,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    allowed={"application/pdf","image/png","image/jpeg","text/csv"}
    if file.content_type not in allowed: raise HTTPException(415,"Only PDF, PNG, JPEG and CSV are allowed")
    data=await file.read()
    if len(data)>settings.max_upload_mb*1024*1024: raise HTTPException(413,"File too large")
    if invoice_id and not db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first():
        raise HTTPException(404,"Invoice not found")
    os.makedirs(settings.upload_dir,exist_ok=True)
    safe_name=os.path.basename(file.filename or "document")
    doc_id=str(uuid.uuid4()); path=os.path.join(settings.upload_dir,doc_id)
    with open(path,"wb") as f: f.write(data)
    doc=Document(id=doc_id,organisation_id=org,invoice_id=invoice_id,filename=safe_name,document_type=document_type,
        storage_path=path,mime_type=file.content_type,size_bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    db.add(doc); db.commit()
    return {"id":doc.id,"filename":doc.filename,"document_type":doc.document_type,"size_bytes":doc.size_bytes,"sha256":doc.sha256}

@router.post("/invoices/{invoice_id}/evidence-checks/run")
def run_evidence_checks(invoice_id: str,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    inv=db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first()
    if not inv: raise HTTPException(404,"Invoice not found")
    docs=db.query(Document).filter_by(invoice_id=invoice_id,organisation_id=org).all()
    types={d.document_type for d in docs}
    requirements=["purchase_order","delivery_proof"]
    db.query(EvidenceCheck).filter_by(invoice_id=invoice_id,organisation_id=org).delete()
    results=[]
    for typ in requirements:
        result="present" if typ in types else "missing"
        check=EvidenceCheck(organisation_id=org,invoice_id=invoice_id,check_type=typ,result=result,details={"message":f"{typ.replace('_',' ').title()} {'attached' if result=='present' else 'not attached'}"})
        db.add(check); results.append({"check_type":typ,"result":result})
    inv.evidence_status="complete" if all(x["result"]=="present" for x in results) else "incomplete"
    audit(db,org,ctx["user"].id,"invoice",inv.id,"evidence_checks_run",{"results":results})
    db.commit()
    return {"invoice_id":invoice_id,"evidence_status":inv.evidence_status,"checks":results,
            "note":"These configurable starter checks only verify document presence, not legal sufficiency or document content."}

@router.get("/exceptions")
def list_exceptions(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    rows=db.query(ExceptionCase).filter_by(organisation_id=org).order_by(ExceptionCase.created_at.desc()).all()
    return [{"id":x.id,"invoice_id":x.invoice_id,"title":x.title,"category":x.category,"severity":x.severity,"status":x.status,"description":x.description,"created_at":x.created_at.isoformat()} for x in rows]

@router.post("/exceptions")
def create_exception(payload: ExceptionIn,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    if not db.query(Invoice).filter_by(id=payload.invoice_id,organisation_id=org).first(): raise HTTPException(404,"Invoice not found")
    case=ExceptionCase(organisation_id=org,**payload.model_dump())
    db.add(case); db.flush(); audit(db,org,ctx["user"].id,"exception",case.id,"created")
    db.commit(); return {"id":case.id,"title":case.title,"status":case.status}

@router.post("/exceptions/{case_id}/resolve")
def resolve_exception(case_id: str,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    case=db.query(ExceptionCase).filter_by(id=case_id,organisation_id=org).first()
    if not case: raise HTTPException(404,"Exception not found")
    case.status="resolved"; case.resolved_at=datetime.now(timezone.utc)
    audit(db,org,ctx["user"].id,"exception",case.id,"resolved"); db.commit()
    return {"success":True,"status":case.status}

@router.get("/payments")
def list_payments(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    rows=db.query(Payment).filter_by(organisation_id=org).order_by(Payment.payment_date.desc()).all()
    return [{"id":p.id,"buyer_id":p.buyer_id,"reference":p.reference,"amount":float(p.amount),"payment_date":p.payment_date.isoformat(),"notes":p.notes} for p in rows]

@router.get("/communications")
def list_communications(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    rows=db.query(Communication).filter_by(organisation_id=org).order_by(Communication.created_at.desc()).limit(200).all()
    return [{"id":c.id,"invoice_id":c.invoice_id,"channel":c.channel,"direction":c.direction,"subject":c.subject,"message":c.message,"created_at":c.created_at.isoformat()} for c in rows]

@router.post("/payments")
def create_payment(payload: PaymentIn,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    if not db.query(Buyer).filter_by(id=payload.buyer_id,organisation_id=org).first(): raise HTTPException(404,"Buyer not found")
    payment=Payment(organisation_id=org,**payload.model_dump())
    db.add(payment); db.flush(); audit(db,org,ctx["user"].id,"payment",payment.id,"created")
    db.commit(); return {"id":payment.id,"reference":payment.reference,"amount":float(payment.amount)}

@router.post("/payments/{payment_id}/allocations")
def allocate_payment(payment_id: str,payload: AllocationIn,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    payment=db.query(Payment).filter_by(id=payment_id,organisation_id=org).first()
    inv=db.query(Invoice).filter_by(id=payload.invoice_id,organisation_id=org).first()
    if not payment or not inv: raise HTTPException(404,"Payment or invoice not found")
    if payment.buyer_id != inv.buyer_id: raise HTTPException(400,"Payment and invoice buyer do not match")
    already=float(db.query(func.coalesce(func.sum(PaymentAllocation.allocated_amount),0)).filter_by(payment_id=payment.id).scalar() or 0)
    inv_paid=float(inv.amount_paid or 0)
    if already+payload.allocated_amount>float(payment.amount): raise HTTPException(400,"Allocation exceeds payment amount")
    if inv_paid+payload.allocated_amount>float(inv.total_amount): raise HTTPException(400,"Allocation exceeds invoice balance")
    db.add(PaymentAllocation(organisation_id=org,payment_id=payment.id,invoice_id=inv.id,allocated_amount=payload.allocated_amount))
    inv.amount_paid=Decimal(str(inv_paid+payload.allocated_amount))
    audit(db,org,ctx["user"].id,"invoice",inv.id,"payment_allocated",{"amount":payload.allocated_amount})
    db.commit(); return {"success":True,"invoice_balance":float(inv.total_amount)-float(inv.amount_paid)}

@router.post("/invoices/{invoice_id}/communications")
def add_communication(invoice_id: str,payload: CommunicationIn,ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    inv=db.query(Invoice).filter_by(id=invoice_id,organisation_id=org).first()
    if not inv: raise HTTPException(404,"Invoice not found")
    c=Communication(organisation_id=org,**payload.model_dump())
    db.add(c); db.commit(); return {"id":c.id,"created_at":c.created_at.isoformat()}

@router.get("/dashboard")
def dashboard(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    invoices=db.query(Invoice).filter_by(organisation_id=org).all()
    today=date.today()
    total=sum(float(i.total_amount) for i in invoices)
    paid=sum(float(i.amount_paid) for i in invoices)
    overdue=sum(max(0,float(i.total_amount)-float(i.amount_paid)) for i in invoices if i.due_date<today)
    open_count=sum(1 for i in invoices if float(i.total_amount)>float(i.amount_paid))
    exceptions=db.query(ExceptionCase).filter_by(organisation_id=org,status="open").count()
    return {"total_receivables":round(total-paid,2),"overdue_amount":round(overdue,2),
            "open_invoices":open_count,"open_exceptions":exceptions,"invoice_count":len(invoices),
            "paid_amount":round(paid,2),"currency":"INR"}

@router.get("/reports/receivables")
def receivables_report(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    return [invoice_dict(i,db.query(Buyer).filter_by(id=i.buyer_id,organisation_id=org).first()) for i in db.query(Invoice).filter_by(organisation_id=org).all()]

@router.get("/audit")
def audit_log(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    rows=db.query(AuditEvent).filter_by(organisation_id=org).order_by(AuditEvent.created_at.desc()).limit(200).all()
    return [{"id":r.id,"entity_type":r.entity_type,"entity_id":r.entity_id,"action":r.action,"details":r.details,"created_at":r.created_at.isoformat()} for r in rows]

@router.get("/evidence")
def evidence_overview(ctx=Depends(tenant_context)):
    db,org=ctx["db"],ctx["organisation_id"]
    invoices=db.query(Invoice).filter_by(organisation_id=org).order_by(Invoice.created_at.desc()).all()
    result=[]
    for inv in invoices:
        buyer=db.query(Buyer).filter_by(id=inv.buyer_id,organisation_id=org).first()
        docs=db.query(Document).filter_by(invoice_id=inv.id,organisation_id=org).all()
        checks=db.query(EvidenceCheck).filter_by(invoice_id=inv.id,organisation_id=org).order_by(EvidenceCheck.created_at.desc()).all()
        types={d.document_type for d in docs}
        required={"purchase_order","delivery_proof"}
        result.append({**invoice_dict(inv,buyer),"documents":[{"id":d.id,"filename":d.filename,"document_type":d.document_type,"size_bytes":d.size_bytes,"created_at":d.created_at.isoformat()} for d in docs],"document_types":sorted(types),"missing_types":sorted(required-types),"readiness":round(len(required & types)/len(required)*100),"checks":[{"id":c.id,"check_type":c.check_type,"result":c.result,"details":c.details,"created_at":c.created_at.isoformat()} for c in checks[:5]]})
    return result

@router.get("/admin/overview")
def admin_overview(ctx=Depends(require_role("owner","admin"))):
    db,org=ctx["db"],ctx["organisation_id"]
    invoices=db.query(Invoice).filter_by(organisation_id=org).all()
    buyers=db.query(Buyer).filter_by(organisation_id=org).count()
    payments=db.query(Payment).filter_by(organisation_id=org).all()
    users=db.query(Membership).filter_by(organisation_id=org,is_active=True).count()
    exceptions=db.query(ExceptionCase).filter_by(organisation_id=org,status="open").count()
    docs=db.query(Document).filter_by(organisation_id=org).count()
    return {"users":users,"buyers":buyers,"invoices":len(invoices),"payments":len(payments),"documents":docs,"open_exceptions":exceptions,"total_billed":round(sum(float(i.total_amount) for i in invoices),2),"total_collected":round(sum(float(i.amount_paid or 0) for i in invoices),2),"role":ctx["role"]}
