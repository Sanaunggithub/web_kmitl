from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

class Suppliers(BaseModel):
    supply_id: int
    supply_name: str

class Products(BaseModel):
    product_id:int  
    product_name:str
    price:int
    supplier:List[Suppliers]

class Customers(BaseModel):
    cust_id:int
    cust_name:str
    products: List[Products]

app = FastAPI()

@app.post('/customer')
async def get_customer(c1: Customers):
    return c1