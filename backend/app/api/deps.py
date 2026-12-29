
from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_user, get_membership

def tenant_context(
    x_organisation_id: str = Header(..., alias="X-Organisation-ID"),
    user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    membership = get_membership(db, user, x_organisation_id)
    return {"user": user, "organisation_id": x_organisation_id, "role": membership.role, "db": db}

def require_role(*roles):
    def checker(ctx=Depends(tenant_context)):
        if ctx["role"] not in roles:
            raise HTTPException(status_code=403, detail="Insufficient role permissions")
        return ctx
    return checker
