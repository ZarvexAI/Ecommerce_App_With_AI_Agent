from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session

from app.database.postgres import get_db
from app.models.user import User

bearer= HTTPBearer()

def get_current_user(credentials = Depends(bearer), db: Session = Depends(get_db)):
    token = credentials.credentials
    user = db.query(User).filter(User.access_token == token).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid access token")
    return user


def require_admin(user:User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin privileges required")
    return user
