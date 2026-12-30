from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database.postgres import get_db
from app.routes.products import ProductRoutes
from app.routes.auth import AuthRoutes

app = FastAPI(title="Zarvex Ecommerce AI Agents")


@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "PostgreSQL connected"}

app.include_router(ProductRoutes, prefix= "/Products", tags= ["Products"])
app.include_router(AuthRoutes, prefix= "/Auth", tags= ["Authentications"])
