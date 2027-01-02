from pydantic import BaseModel, Field

class CartValidations(BaseModel):
    product_id : int
    quantity : int = Field(gt=0)

class CartUpdateValidations(BaseModel):
    quantity : int = Field(gt=0)
    