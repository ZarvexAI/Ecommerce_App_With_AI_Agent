# @ProductRoutes.post("/Create", status_code=201)
# @ProductRoutes.get("/GetAll", status_code=200)
# @ProductRoutes.get("/GetById/{product_id}", status_code=200)
# @ProductRoutes.put("/Update/{product_id}", status_code=200)
# @ProductRoutes.patch("/UpdateStock/{product_id}", status_code=200)
# @ProductRoutes.delete("/Delete/{product_id}", status_code=200)

from fastapi import API_Router, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemt import func
from database.postgres import get_db
from models.product import Product
from schemas.product import ProductValidations, StockValidations

ProductRoutes= API_Router()

@ProductRoutes.post("/create", status_code=201)
def create_product(product_data:ProductValidations, db:Session = Depends(get_db)):
    try:
        product= db.query(Product).filter(Product.is_active==True).all()
        for item in product:
            if item.name.lower() == product_data.name.lower().strip():
                raise HTTPException(status_code= 400, details= "Product already exists")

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
        db.refresh()
        
        {
            "status":"success",
            "data":new_product,
            "message":"product created successfuly"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code= 500, detail= str(e))


@ProductRoutes.get("/GetAll", status_code= 200)
def get_all(search:str|None,category:str|None ,db:Session=Depends(get_db)):
    try:
        product= db.query(Product).filter(Product.is_active== True).all()
        if search:
            query= query.filter(Product.name.ilike(f"%{search}%"))
        if category:
            query=query.filter(Product.category.ilike(category))
        product.filter().all()

        return{
            "status":"success",
            "data":product,
            "message":"Product fetched successfuly"
        }

    except Exception as e:
        raise HTTPException(status_code=500, details=str(e))


@ProductRoutes.get("/GetbyID{product_id}",status_code= 200)
def getbyID (product_id:int|str, db: Session = Depends(get_db)):
    try:
        product=db.query(Product).filter(Product.id==product_id,Product.is_active==True).first()
        if not product:
            raise HTTPException(status_code=404, details= "Product not found")
        return{
            "status":"success",
            "data":product,
            "message":"product fetched succesasfuly"
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code= 500, details=str(e))

@ProductRoutes.update("/Update{product_id}",status_code=200)
def update_product(product_id:int|str, new_data: ProductValidations, db: Session = Depends(get_db)):
    try:


    except Exception as e:
        return{
            "status":"error",
            "data":[],
            "message":str(e)
        }