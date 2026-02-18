
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import Site
from app.dependencies.auth import current_user

router = APIRouter()

@router.get("/summary")
def esg_summary(db: Session = Depends(get_db), user=Depends(current_user)):
    sites = db.query(Site).filter(Site.organization_id == user.organization_id).all()
    total_kwh = sum(s.annual_kwh for s in sites)
    co2_saved = total_kwh * 0.00018
    return {"total_kwh": total_kwh, "co2_saved_tonnes": co2_saved}
