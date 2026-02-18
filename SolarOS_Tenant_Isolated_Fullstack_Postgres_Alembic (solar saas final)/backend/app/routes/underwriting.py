
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import Site
from app.dependencies.auth import current_user

router = APIRouter()

@router.get("/risk")
def risk_score(db: Session = Depends(get_db), user=Depends(current_user)):
    sites = db.query(Site).filter(Site.organization_id == user.organization_id).all()
    score = 0.5 if len(sites) < 3 else 0.2
    return {"portfolio_size": len(sites), "risk_score": score}
