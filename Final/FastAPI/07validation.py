from fastapi import FastAPI
from pydantic import BaseModel, SecretStr, HttpUrl, Json, validator
from typing import Dict

class Employee(BaseModel):
    id: str
    pwd: SecretStr
    salary: int
    details: Json
    FBprofile: HttpUrl

app = FastAPI()

@app.post('/employee')
async def addNew(emp: Employee):
    return emp


# custom validation
@validator('id')
def alphanum(cls, x):
    if x.isalnum() == False:
        raise ValueError('Must be alphanumeric')
    
    return x