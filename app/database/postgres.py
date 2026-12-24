from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import POSTGRES_URL

engine = create_engine(POSTGRES_URL)       
SessionLocal = sessionmaker(bind=engine)    
Base = declarative_base()                  


def get_db():
    db = SessionLocal()
    try:
        yield db        
    finally:
        db.close()      