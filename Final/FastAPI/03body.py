from fastapi import FastAPI, Body, Request

app = FastAPI()

# Body() is used to declare that a parameter should come from the request body (usually JSON)
@app.post('/products')
async def add_products(
    request:Request, 
    id:int = Body(),
    name: str = Body(..., min_length=1, description="Product name"),
    price: float = Body(..., gt=0, description="Product price"),
    stock: int = Body(..., ge=0, description="Stock quantity")
):

    product = {
        "id": id,
        "name": name,
        "price": price,
        "stock": stock
    }
    return product