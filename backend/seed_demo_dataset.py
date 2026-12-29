"""Add a larger, clearly synthetic ClearDues demo dataset. Safe to run repeatedly."""
from datetime import date, timedelta
from decimal import Decimal
from app.core.database import Base, engine, SessionLocal
from app.models.entities import User, Organisation, Membership, Buyer, Invoice, ExceptionCase, Payment, Communication

Base.metadata.create_all(bind=engine)
db=SessionLocal()
try:
    user=db.query(User).filter_by(email="owner@cleardues.local").first()
    if not user:
        raise SystemExit("Demo owner not found. Start the backend once to create the demo account, then run this script.")
    membership=db.query(Membership).filter_by(user_id=user.id,is_active=True).first()
    if not membership:
        raise SystemExit("Demo owner has no active organisation membership.")
    org_id=membership.organisation_id
    buyer_specs=[
        ("Northstar Auto Systems","33AAACN1111A1Z1","ap@northstar.example"),
        ("BluePeak Industrial Supply","33AABCB2222B1Z2","finance@bluepeak.example"),
        ("Evergreen Packaging Works","33AAACE3333C1Z3","accounts@evergreen.example"),
        ("Atlas Precision Tools","33AAACA4444D1Z4","payables@atlas.example"),
    ]
    buyers={b.name:b for b in db.query(Buyer).filter_by(organisation_id=org_id).all()}
    for name,gstin,email in buyer_specs:
        if name not in buyers:
            b=Buyer(organisation_id=org_id,name=name,gstin=gstin,email=email);db.add(b);db.flush();buyers[name]=b
    today=date.today()
    specs=[
      ("ACI-DEMO-2001","Northstar Auto Systems",-55,-25,186000,33480,0,"incomplete","query"),
      ("ACI-DEMO-2002","BluePeak Industrial Supply",-34,-4,92000,16560,50000,"complete","accepted"),
      ("ACI-DEMO-2003","Evergreen Packaging Works",-18,12,145000,26100,0,"pending","submitted"),
      ("ACI-DEMO-2004","Atlas Precision Tools",-70,-40,68000,12240,80240,"complete","accepted"),
      ("ACI-DEMO-2005","Meridian Manufacturing",-12,18,210000,37800,0,"incomplete","not_submitted"),
      ("ACI-DEMO-2006","Southern Components Ltd",-28,2,78000,14040,25000,"complete","accepted"),
      ("ACI-DEMO-2007","Vertex Engineering",-7,23,125000,22500,0,"pending","submitted"),
      ("ACI-DEMO-2008","Northstar Auto Systems",-42,-12,54000,9720,0,"incomplete","disputed"),
    ]
    existing={x.invoice_number for x in db.query(Invoice).filter_by(organisation_id=org_id).all()}
    added=[]
    for number,buyer_name,inv_days,due_days,sub,tax,paid,evidence,acceptance in specs:
        if number in existing: continue
        buyer=buyers.get(buyer_name) or db.query(Buyer).filter_by(organisation_id=org_id,name=buyer_name).first()
        if not buyer:
            buyer=Buyer(organisation_id=org_id,name=buyer_name);db.add(buyer);db.flush()
        inv=Invoice(organisation_id=org_id,buyer_id=buyer.id,invoice_number=number,invoice_date=today+timedelta(days=inv_days),due_date=today+timedelta(days=due_days),subtotal=Decimal(str(sub)),tax_amount=Decimal(str(tax)),total_amount=Decimal(str(sub+tax)),amount_paid=Decimal(str(paid)),evidence_status=evidence,acceptance_status=acceptance,notes="Synthetic demo record for ClearDues evaluation.")
        db.add(inv);db.flush();added.append(inv)
    db.flush()
    if added:
        for inv in added:
            if inv.evidence_status=="incomplete":
                db.add(ExceptionCase(organisation_id=org_id,invoice_id=inv.id,title="Supporting document requires review",category="documentation",severity="medium",status="open",description="Synthetic demo exception. Confirm the actual document requirement with the buyer."))
    # Extend to a useful, deterministic dataset for charts, queues and operational insights.
    all_buyers=db.query(Buyer).filter_by(organisation_id=org_id).all()
    existing={x.invoice_number for x in db.query(Invoice).filter_by(organisation_id=org_id).all()}
    statuses=[("complete","accepted"),("pending","submitted"),("incomplete","query"),("complete","partially_accepted"),("incomplete","disputed"),("pending","not_submitted")]
    generated=0
    for n in range(2009,2045):
        number=f"ACI-DEMO-{n}"
        if number in existing: continue
        buyer=all_buyers[(n-2009)%len(all_buyers)]
        offset=(n*7)%115-75; due_offset=offset+((n*3)%48)-8
        subtotal=Decimal(str(28000+((n*7919)%245000)))
        tax=(subtotal*Decimal("0.18")).quantize(Decimal("0.01"))
        total=subtotal+tax
        paid=Decimal("0") if n%4 else (total*Decimal("0.35")).quantize(Decimal("0.01"))
        evidence,acceptance=statuses[n%len(statuses)]
        inv=Invoice(organisation_id=org_id,buyer_id=buyer.id,invoice_number=number,invoice_date=today+timedelta(days=offset),due_date=today+timedelta(days=due_offset),subtotal=subtotal,tax_amount=tax,total_amount=total,amount_paid=paid,evidence_status=evidence,acceptance_status=acceptance,notes="Synthetic demo data — not a real customer transaction.")
        db.add(inv); db.flush(); generated+=1
        if evidence=="incomplete" and n%2==0:
            db.add(ExceptionCase(organisation_id=org_id,invoice_id=inv.id,title="Supporting evidence needs follow-up",category="documentation",severity="high" if n%4==0 else "medium",status="open" if n%3 else "resolved",description="Synthetic demo exception. Review the buyer's actual documentation requirements."))
    db.flush()
    # Add sample receipts and communication records without changing invoice balances.
    existing_refs={p.reference for p in db.query(Payment).filter_by(organisation_id=org_id).all()}
    for idx,buyer in enumerate(all_buyers):
        ref=f"DEMO-RECEIPT-{idx+1:03d}"
        if ref not in existing_refs:
            db.add(Payment(organisation_id=org_id,buyer_id=buyer.id,reference=ref,amount=Decimal(str(35000+idx*18750)),payment_date=today-timedelta(days=idx*5+2),notes="Synthetic demo receipt; allocate only during workflow testing."))
    existing_comms=db.query(Communication).filter_by(organisation_id=org_id).count()
    if existing_comms<18:
        sample_invoices=db.query(Invoice).filter_by(organisation_id=org_id).order_by(Invoice.created_at.desc()).limit(24).all()
        for idx,inv in enumerate(sample_invoices):
            db.add(Communication(organisation_id=org_id,invoice_id=inv.id,channel=["email","phone","manual","whatsapp"][idx%4],direction="outbound" if idx%3 else "inbound",subject=["Invoice submission follow-up","Purchase order confirmation","Payment status enquiry","Delivery acknowledgement"][idx%4],message="Synthetic demo communication log. No message was sent externally."))
    db.commit()
    print(f"Demo dataset ready. Added {len(added)+generated} synthetic invoices; organisation now has {db.query(Invoice).filter_by(organisation_id=org_id).count()} invoices, {db.query(Payment).filter_by(organisation_id=org_id).count()} payments and {db.query(Communication).filter_by(organisation_id=org_id).count()} communication logs.")
finally:
    db.close()
