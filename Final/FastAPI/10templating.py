from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

template = Jinja2Templates(directory="templates")


@app.get('/{name}', response_class=HTMLResponse)
async def index(request: Request, name:str):
    return template.TemplateResponse("hello.html", {"request": request, "name": name})

@app.get('/employee/{name}/{salary}' , response_class=HTMLResponse)
async def get_employee(request: Request, name:str, salary: int):
    data = {
        "name" : name,
        "salary": salary
    }

    return template.TemplateResponse("conditional.html", {"request": request, "data" : data})
