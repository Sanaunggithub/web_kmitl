from fastapi import FastAPI, Path, Query
from typing import Optional

app = FastAPI()

# Path() = Gets values from the URL path. Always required
# Query() = Gets app = FastAPI()values from the query string (?key=value). Can be optional.

# Path parameters: only exist if you define them in the URL, e.g. /product/{id}.
# Query parameters: only exist if you define them with Query() or as simple function arguments with defaults.

# Path(...) = means required
# Path(None) = means optional

@app.get("/employee/{name}/branch/{branch_id}")
async def get_employee(branch_id:int , name:str = Path(None, min_length=10), brname:str = Query(None, min_length= 5, max_length = 10), age:Optional[int] = None):
    employee = {
        'name': name,
        'branch': brname,
        'branch_id': branch_id,
        'age': age
    }

    return employee