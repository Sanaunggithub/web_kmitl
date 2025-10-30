from fastapi import FastAPI, Path
from typing import Optional
app = FastAPI()

@app.get("/employee/{name}/branch/{branch_id}")
#order in parameter matter. name should come first.
# id > 0, id <=100
async def get_employee(name:str, brname:str, branch_id:int = Path(1,gt=0,le=100), age:Optional[int] = None):
    employee = {
        'name': name,
        'branch': brname,
        'branch_id': branch_id,
        'age': age
    }

    return employee