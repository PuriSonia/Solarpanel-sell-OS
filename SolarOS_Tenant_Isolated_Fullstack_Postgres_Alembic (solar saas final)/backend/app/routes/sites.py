
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import Site
from app.dependencies.auth import current_user

router = APIRouter()

@router.get("/")
def list_sites(db: Session = Depends(get_db), user=Depends(current_user)):
    return db.query(Site).filter(Site.organization_id == user.organization_id).all()

@router.post("/")
def create_site(name:str, capacity_mw:float, revenue:float, kwh:float,
                db: Session = Depends(get_db), user=Depends(current_user)):
    site = Site(
        name=name,
        capacity_mw=capacity_mw,
        annual_revenue=revenue,
        annual_kwh=kwh,
        organization_id=user.organization_id
    )
    db.add(site)
    db.commit()
    db.refresh(site)
    return site
