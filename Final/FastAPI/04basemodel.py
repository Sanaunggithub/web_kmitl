from fastapi import FastAPI
from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    price:float
    stock:int

app = FastAPI()

#product will come from request body.   
@app.post('/product')
async def add_product(product: Product):
    dct = product.dict() #change pydantic model into dict
    return dct
