
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.models import User
from app.services.auth import decode_token

bearer = HTTPBearer()

def current_user(token=Depends(bearer), db: Session=Depends(get_db)):
    try:
        data = decode_token(token.credentials)
    except:
        raise HTTPException(401, "Invalid token")
    user = db.query(User).filter(User.email == data["sub"]).first()
    if not user:
        raise HTTPException(401, "User not found")
    return user
