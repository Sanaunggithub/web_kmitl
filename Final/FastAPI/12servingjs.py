from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

template = Jinja2Templates(directory="templates")

@app.get('/test/{name}', response_class=HTMLResponse)
async def test(request: Request, name:str):
    data = { "name": name}

    return template.TemplateResponse('static.html', {"request":request, "data" : data})