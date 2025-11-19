from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
from app.web.mock_data import generate_mock_data

app = FastAPI(title="Earthshine Dashboard")

# Setup Templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Renders the main dashboard."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/energy")
async def get_energy_data():
    """Returns mock energy data for the graph."""
    return generate_mock_data(years=5)
