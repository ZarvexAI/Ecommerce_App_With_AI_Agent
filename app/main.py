from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database.postgres import get_db
from routes.products import ProductRoutes

app = FastAPI(title="Zarvex Ecommerce AI Agents")


@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "PostgreSQL connected"}

app.include_router(ProductRoutes, prefix= "/Products", tags= ["Post"])