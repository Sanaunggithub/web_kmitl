from fastapi import FastAPI, Path, Query
from typing import Optional

app = FastAPI()

@app.get("/employee/{name}/branch/{branch_id}")
async def get_employee(
    name: str = Path(..., description="Employee name"),
    branch_id: int = Path(..., gt=0, le=100, description="Branch ID between 1 and 100"),
    brname: Optional[str] = Query(None, description="Branch name (optional)"),
    age: Optional[int] = Query(None, description="Age (optional)")
):
    employee = {
        "name": name,
        "branch_id": branch_id,
        "branch": brname,
        "age": age
    }
    return employee
