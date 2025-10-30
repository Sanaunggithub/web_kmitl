from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/form_page", response_class=HTMLResponse)
async def form_page(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})


@app.post("/form")
async def get_form(name:str = Form(...), add:str= Form(...), Post:str = Form(...)):
    return {"Name": name, "Address": add, "Post Applied": Post} # id and this must be same