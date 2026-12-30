# @ProductRoutes.post("/Create", status_code=201)
# @ProductRoutes.get("/GetAll", status_code=200)
# @ProductRoutes.get("/GetById/{product_id}", status_code=200)
# @ProductRoutes.put("/Update/{product_id}", status_code=200)
# @ProductRoutes.patch("/UpdateStock/{product_id}", status_code=200)
# @ProductRoutes.delete("/Delete/{product_id}", status_code=200)

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.postgres import get_db
from app.models.product import Product
from app.schemas.product import ProductValidations, StockValidations, ProductUpdate

ProductRoutes= APIRouter()

@ProductRoutes.post("/Create", status_code=201)
def create_product(product_data:ProductValidations, db:Session = Depends(get_db)):
    try:
        product= db.query(Product).filter(Product.is_active==True).all()
        for item in product:
            if item.name.lower() == product_data.name.lower().strip():
                raise HTTPException(status_code= 400, detail= "Product already exists")

        new_product=Product(
            name=product_data.name,
            description=product_data.description,
            price=product_data.price,
            stock_quantity=product_data.stock_quantity,
            low_stock_limit=product_data.low_stock_limit,
            category=product_data.category,
            image_url=product_data.image_url
        )
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return{
                "status":"success",
                "data":new_product,
                "message":"product created successfuly"
            }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code= 500, detail= str(e))


@ProductRoutes.get("/GetAll", status_code= 200)
def get_all(search:str|None=None,category:str|None=None ,db:Session=Depends(get_db)):
    try:
        query= db.query(Product).filter(Product.is_active== True)
        if search:
            query= query.filter(Product.name.ilike(f"%{search}%"))
        if category:
            query=query.filter(Product.category.ilike(category))
        products = query.filter().all()

        return{
            "status":"success",
            "data":products,
            "message":"Product fetched successfuly"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@ProductRoutes.get("/GetByID/{product_id}",status_code= 200)
def getbyID (product_id:int, db: Session = Depends(get_db)):
    try:
        product=db.query(Product).filter(Product.id==product_id,Product.is_active==True).first()
        if not product:
            raise HTTPException(status_code=404, detail= "Product not found")
        return{
            "status":"success",
            "data":product,
            "message":"product fetched succesasfuly"
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code= 500, detail=str(e))



@ProductRoutes.put("/Update/{product_id}")
def update_product(product_id: int, updated_data: ProductUpdate, db: Session = Depends(get_db)):
    try:
        product = db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        changes = updated_data.model_dump(exclude_unset=True, exclude_none=True)    

        if "name" in changes:
            changes["name"] = changes["name"].strip()
            products = db.query(Product).filter(Product.is_active == True).all()
            for item in products:
                if item.id != product_id and item.name.lower() == changes["name"].lower():
                    raise HTTPException(status_code=400, detail="Product name already exists")

        if "category" in changes:
            changes["category"] = changes["category"].strip()

        if changes:
            db.query(Product).filter(Product.id == product_id).update(changes)
            db.commit()
            db.refresh(product)

        return {"status": "Success", "data": product, "message": "Product updated successfully"}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



@ProductRoutes.patch("Stock/{product_id}")
def update_stock(product_id: int, stock_data: StockValidations, db: Session = Depends(get_db)):
    try:
        product = db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        if product.stock_quantity + stock_data.quantity < 0:
            raise HTTPException(status_code=400, detail="Not enough stock")

        product.stock_quantity = product.stock_quantity + stock_data.quantity
        db.commit()
        db.refresh(product)
        return {"status": "Success",
                "data": product, 
                "message": "Stock updated successfully"}
  
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@ProductRoutes.delete("/Delete/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    try:
        product = db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")

        product.is_active = False
        db.commit()
        return {"status": "Success", 
                "data": [], 
                "message": "Product deleted successfully"}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
