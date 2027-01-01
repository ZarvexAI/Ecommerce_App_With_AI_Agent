from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from app.database.postgres import Base


class Cart(Base):
    __tablename__ = "carts"
    
    id = Column(Integer, primary_key=True)
    user_id= Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    
    __table_args__ = (UniqueConstraint("user_id", "product_id"),)


