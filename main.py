# main.py

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from agents import run_query

app = FastAPI()

# For frontend
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# Home Route
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# API Endpoint for Agent Query
@app.post("/ask")
async def ask_ai(data: dict):
    user_query = data.get("query", "")
    result = run_query(user_query)
    return JSONResponse({"response": result})