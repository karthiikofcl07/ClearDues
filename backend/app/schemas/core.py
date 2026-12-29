
from datetime import date
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class RegisterIn(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=160)
    password: str = Field(min_length=10, max_length=128)
    organisation_name: str = Field(min_length=2, max_length=200)

class LoginIn(BaseModel):
    # Accept local demo domains such as .local; account lookup still validates the exact user.
    email: str
    password: str

class BuyerIn(BaseModel):
    name: str
    gstin: str | None = None
    email: EmailStr | None = None
    phone: str | None = None

class InvoiceIn(BaseModel):
    buyer_id: str
    invoice_number: str
    invoice_date: date
    due_date: date
    subtotal: float = Field(ge=0)
    tax_amount: float = Field(default=0, ge=0)
    total_amount: float = Field(gt=0)
    currency: str = "INR"
    notes: str | None = None

class PaymentIn(BaseModel):
    buyer_id: str
    reference: str
    amount: float = Field(gt=0)
    payment_date: date
    notes: str | None = None

class AllocationIn(BaseModel):
    invoice_id: str
    allocated_amount: float = Field(gt=0)

class ExceptionIn(BaseModel):
    invoice_id: str
    title: str
    category: str = "documentation"
    severity: str = "medium"
    description: str

class CommunicationIn(BaseModel):
    invoice_id: str
    channel: str = "manual"
    direction: str = "outbound"
    subject: str | None = None
    message: str

class AcceptanceIn(BaseModel):
    event_type: str
    note: str | None = None

class Config:
    from_attributes = True
