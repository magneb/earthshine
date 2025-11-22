from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import json


app = FastAPI(title="Earthshine Dashboard")

# Setup Templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

from app.db import Database
import os

# Database connection for the web app
DB_URL = os.getenv("DATABASE_URL", "postgresql://earthshine:password@db:5432/earthshine")

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Renders the main dashboard."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/energy")
async def get_energy_data():
    """Returns real energy data from the database."""
    db = Database(DB_URL)
    await db.connect()
    try:
        # Query for daily average energy
        # We want to aggregate by day if there are multiple images per day?
        # Or just return all data points?
        # Let's return all points for now, sorted by date.
        query = """
            SELECT timestamp, absorbed_energy, albedo, centroid_coordinates, dscovr_j2000_position, sun_j2000_position, attitude_quaternions
            FROM images 
            WHERE absorbed_energy IS NOT NULL 
            ORDER BY timestamp ASC
        """
        rows = await db.pool.fetch(query)
        
        data = []
        for row in rows:
            data.append({
                "date": row['timestamp'].strftime("%Y-%m-%d %H:%M:%S"), # Use timestamp for precision
                # Actually the graph expects "date" label.
                # If we have multiple per day, maybe we should use timestamp.
                # Let's use timestamp for the x-axis label.
                "absorbed_energy": row['absorbed_energy'],
                "albedo": row['albedo'],
                "centroid_coordinates": json.loads(row['centroid_coordinates']) if row['centroid_coordinates'] else None,
                "dscovr_j2000_position": json.loads(row['dscovr_j2000_position']) if row['dscovr_j2000_position'] else None,
                "sun_j2000_position": json.loads(row['sun_j2000_position']) if row['sun_j2000_position'] else None,
                "attitude_quaternions": json.loads(row['attitude_quaternions']) if row['attitude_quaternions'] else None
            })
        return data
    finally:
        await db.close()
