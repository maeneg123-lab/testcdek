from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from main import search_city, destanation, order

app = FastAPI()
result = ""

# Подключаем статику и шаблоны
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# 1. Главная страница
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html", context={"result": result})

@app.get("/destanttest", response_class=HTMLResponse)
async def destant(request: Request):
    return templates.TemplateResponse(request=request, name="destant.html", context={"result": result})

@app.get("/create_order", response_class=HTMLResponse)
async def destant(request: Request):
    return templates.TemplateResponse(request=request, name="create_order.html", context={"result": result})

@app.post("/submit", response_class=HTMLResponse)
async def add_root(request: Request, name: str = Form(...)):
    global result
    result = search_city(name)
    return RedirectResponse(url=f"/", status_code=303)

@app.post("/submitsect", response_class=HTMLResponse)
async def add_destant(request: Request, name: str = Form(...)):
    global result
    result = destanation("рязань",name)
    return RedirectResponse(url=f"/destanttest", status_code=303)

@app.post("/order", response_class=HTMLResponse)
async def add_destant(request: Request, city: str = Form(...), addres: str = Form(...), name: str = Form(...), amount: int = Form(...), cost: int = Form(...), weight: int = Form(...)):
    result = order(city, weight, name, cost, amount, addres)
    return templates.TemplateResponse(request=request, name="result.html", context={"result": result})