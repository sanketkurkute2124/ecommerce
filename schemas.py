from pydantic import BaseModel

class ProductUpdate(BaseModel):
    name:str
    description:str
    price:float
    quantity:int
    
class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    quantity: int    