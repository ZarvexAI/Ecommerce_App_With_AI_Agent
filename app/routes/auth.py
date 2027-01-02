import secrets
from fastapi import APIRouter, Depends, HTTPException
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
from app.database.postgres import get_db
from app.models.user import User
from app.dependencies import get_current_user
from app.schemas.user import RegisterValidation, LoginValidation

AuthRoutes= APIRouter()
password_hasher = PasswordHash.recommended()

@AuthRoutes.post("/register", status_code=201)
def register(data:RegisterValidation, db : Session = Depends(get_db)):
    try:
        email=data.email.lower()
        existing_user = db.query(User).filter(User.email == email).first()
        
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        
        hashed_password = password_hasher.hash(data.password)
        new_user = User(full_name=data.full_name, email=email, password_hash=hashed_password)
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {"status":"success",
                "data": {"id": new_user.id, "full_name": new_user.full_name, "email": new_user.email},
                "message": "User registered successfully"}
    
    except HTTPException:
        raise                       
    except Exception:
        db.rollback()               
        raise HTTPException(status_code=500, detail="Registration failed")


@AuthRoutes.post("/login", status_code = 200)
def login(data:LoginValidation , db : Session = Depends(get_db)):
    try:
        email= data.email.lower()
        user = db.query(User).filter(User.email==email).first()
        if not user or not password_hasher.verify(data.password,user.password_hash):
            raise HTTPException (status_code = 401, detail = "Wrong email or password")
        
        user.access_token = secrets.token_urlsafe(32)
        db.commit()
        return {"access_token": user.access_token, "token_type": "bearer"}
    except HTTPException:
        raise     
    except Exception as e:
        print("LOGIN ERROR:", repr(e))  
        db.rollback()
        raise HTTPException(status_code=500, detail="Login failed")


@AuthRoutes.get("/getme", status_code = 200)
def getme(user: User = Depends(get_current_user)):
    return {
        "id":user.id,
        "full_name": user.full_name,
        "email": user.email,
        "role": user.role}
    