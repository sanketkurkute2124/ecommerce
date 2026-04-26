
from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int


# from pydantic import BaseModel

# class CategoryBase(BaseModel):
#     id: int
#     name: str
#     class Config:
#         orm_mode = True


# class ProductBase(BaseModel):
#     id: int
#     name: str
#     price: int
#     category: CategoryBase   # 👈 join result
#     class Config:
#         orm_mode = True



        
   