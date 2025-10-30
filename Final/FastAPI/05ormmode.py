from pydantic import BaseModel
from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base

# Any class that inherits from Base becomes a table-mapped ORM model.
Base = declarative_base()

# Product (Pydantic) → handles API requests/responses or data validation.
class Product(BaseModel):
    id:int
    name:str
    price:float
    stock:int

    class Config:
        orm_mode = True

#sqlalchemy orm database table
# ProductORM → handles database operations.
class ProductORM(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key = True, nullable = False)
    name = Column(String(63), unique= True)
    price = Column(Float)
    stock = Column(Integer)

#alchemy object
prod_alchemy = ProductORM(id=1, name='bread', price = 2.5, stock= 50)


# Pydantic’s from_orm() method:
# Takes an ORM instance (prod_alchemy)
# Reads its attributes (id, name, price, stock)
# Validates them against the Product model schema
# Creates a new Pydantic model instance with the same data

product = Product.from_orm(prod_alchemy) # Product(id=1, name='bread', price=2.5, stock=50)