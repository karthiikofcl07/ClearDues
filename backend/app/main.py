
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import Base, engine, SessionLocal
from app.api.routes import router
from app.models.entities import User, Organisation, Membership, Buyer, Invoice, ExceptionCase
from app.core.security import hash_password
from datetime import date, timedelta
from decimal import Decimal

app = FastAPI(title="ClearDues API", version="1.0.0", description="Invoice Evidence & Acceptance Intelligence")
origins=[x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware,allow_origins=origins,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
app.include_router(router,prefix="/api/v1")

@app.get("/")
def root():
    return {"service": "ClearDues API", "status": "ok", "docs": "/docs", "api": "/api/v1"}

@app.get("/health")
def health():
    return {"status": "ok", "service": "cleardues-api"}

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)
    if not settings.seed_demo: return
    db=SessionLocal()
    try:
        user=db.query(User).filter_by(email="owner@cleardues.local").first()
        if user: return
        user=User(email="owner@cleardues.local",full_name="ClearDues Demo Owner",password_hash=hash_password("ClearDuesDemo!2026"))
        org=Organisation(name="Apex Industrial Components",legal_name="Apex Industrial Components Pvt Ltd",gstin="33ABCDE1234F1Z5")
        db.add_all([user,org]); db.flush()
        db.add(Membership(user_id=user.id,organisation_id=org.id,role="owner"))
        buyers=[
            Buyer(organisation_id=org.id,name="Meridian Manufacturing",gstin="33AAACM1234A1Z1",email="accounts@meridian.example"),
            Buyer(organisation_id=org.id,name="Southern Components Ltd",gstin="33AABCS5678B1Z2",email="finance@southern.example"),
            Buyer(organisation_id=org.id,name="Vertex Engineering",gstin="33AACCV9012C1Z3",email="ap@vertex.example")
        ]
        db.add_all(buyers); db.flush()
        today=date.today()
        invs=[
            Invoice(organisation_id=org.id,buyer_id=buyers[0].id,invoice_number="ACI-2026-1042",invoice_date=today-timedelta(days=42),due_date=today-timedelta(days=12),subtotal=Decimal("211864.41"),tax_amount=Decimal("38135.59"),total_amount=Decimal("250000"),amount_paid=Decimal("0"),evidence_status="incomplete",acceptance_status="query",notes="Demo record: buyer requested goods receipt acknowledgement."),
            Invoice(organisation_id=org.id,buyer_id=buyers[1].id,invoice_number="ACI-2026-1043",invoice_date=today-timedelta(days=20),due_date=today+timedelta(days=10),subtotal=Decimal("120000"),tax_amount=Decimal("21600"),total_amount=Decimal("141600"),amount_paid=Decimal("50000"),evidence_status="complete",acceptance_status="accepted"),
            Invoice(organisation_id=org.id,buyer_id=buyers[2].id,invoice_number="ACI-2026-1044",invoice_date=today-timedelta(days=8),due_date=today+timedelta(days=22),subtotal=Decimal("80000"),tax_amount=Decimal("14400"),total_amount=Decimal("94400"),amount_paid=Decimal("0"),evidence_status="pending",acceptance_status="not_submitted")
        ]
        db.add_all(invs); db.flush()
        db.add(ExceptionCase(organisation_id=org.id,invoice_id=invs[0].id,title="Goods receipt acknowledgement missing",category="documentation",severity="high",status="open",description="Buyer query indicates a goods receipt acknowledgement may be required. Confirm with buyer."))
        db.commit()
    finally: db.close()
