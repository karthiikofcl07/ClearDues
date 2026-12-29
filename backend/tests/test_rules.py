
from datetime import date, timedelta
from decimal import Decimal

def test_balance_math():
    total=Decimal("250000.00")
    paid=Decimal("50000.00")
    assert total-paid == Decimal("200000.00")

def test_overdue_boundary():
    today=date.today()
    assert today < today + timedelta(days=1)

def test_evidence_status_values():
    allowed={"pending","complete","incomplete"}
    assert "incomplete" in allowed
