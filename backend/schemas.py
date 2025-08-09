from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class ProductBase(BaseModel):
    name: str
    price: float
    description: str

class ProductOut(ProductBase):
    id: int
    class Config:
        orm_mode = True

class CartItemCreate(BaseModel):
    product_id: int
    quantity: int
