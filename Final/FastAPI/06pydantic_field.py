from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

class Student(BaseModel):
    id:int
    name:str
    subject:Dict[str, int] # str is for key, int is for value

app = FastAPI()

@app.post("/students")
async def add_student(student: Student):
    return student

#JSON request Body
{
  "id": 1,
  "name": "Alice",
  "subject": {"math": 90, "english": 85}
}
