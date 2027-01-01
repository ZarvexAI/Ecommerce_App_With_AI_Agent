from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from decimals import Decimal

from app.models.cart import Cart
from app.models.product import Product
from app.models.user import User
from app.schemas.cart import CartValidations, CartUpdateValidations
from app.database.postgres import get_db
from app.dependencies import get_current_user

CartRoutes = APIRouter()

@CartRoutes.post("/create", status_code=201)
def add_to_cart(data: CartValidations, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    try:
        product = db.query(Product).filter(Product.id == data.product_id).first()

        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        if not product.is_active:
            raise HTTPException(status_code=400, detail="Product is inactive")

        existing_item = db.query(Cart).filter(Cart.user_id == user.id, Cart.product_id == data.product_id).first()

        if existing_item:
            new_quantity = existing_item.quantity + data.quantity
        else:
            new_quantity = data.quantity

        if new_quantity > product.stock_quantity:
            raise HTTPException(
                status_code=400,
                detail=f"Only {product.stock_quantity} items available in stock"
            )

        if existing_item:
            existing_item.quantity = new_quantity
        else:
            new_item = Cart(
                user_id=user.id,
                product_id=data.product_id,
                quantity=data.quantity
            )
            db.add(new_item)

        db.commit()

        return {
            "status": "success",
            "message": "Product added to cart successfully"
        }

    except HTTPException:
        raise

    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Something went wrong: {str(e)}"
        )