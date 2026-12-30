from sqlalchemy import Column, DateTime, Integer, String, func  
from app.database.postgres import Base                           

class User(Base):                                 
    __tablename__ = "users"                        
    id = Column(Integer, primary_key=True)        
    full_name = Column(String(100), nullable=False) 
    email = Column(String(150), nullable=False, unique=True)   
    password_hash = Column(String(255), nullable=False)      
    role = Column(String(20), nullable=False, default="customer")  
    access_token = Column(String(100), nullable=True, unique=True) 
    created_at = Column(DateTime, server_default=func.now())   