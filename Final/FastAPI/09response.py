from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get('/hello/{name}', response_class=HTMLResponse)
async def index(name:str):
    ret = f'''
    <html>
    <body>
        <h2>Hello {name} </h2>
    </body>
    </html>
    '''

    return HTMLResponse(content=ret)