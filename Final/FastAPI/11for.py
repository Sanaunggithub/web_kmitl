from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

template = Jinja2Templates(directory="templates")

@app.get('/profile', response_class=HTMLResponse)
async def info(request: Request):
    data = {
        "name": "San",
        "languages": ["Python", "Java", "Ruby"]
    }

    return template.TemplateResponse("for.html", {"request": request, "data" : data})