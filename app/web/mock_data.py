import math
from datetime import datetime, timedelta
from typing import List, Dict, Any

def generate_mock_data(years: int = 5) -> List[Dict[str, Any]]:
    """
    Generates mock daily energy data for the specified number of years.
    Simulates seasonal variation using a sine wave.
    """
    data = []
    start_date = datetime.now() - timedelta(days=365 * years)
    
    # Constants for simulation
    # Earth receives approx 174 Petawatts (PW) of solar radiation in the upper atmosphere.
    # Absorbed is roughly 70% of that (~122 PW).
    base_absorbed = 122.0  # Petawatts
    amplitude = 5.0        # Seasonal variation amplitude (PW)
    period = 365.25        # Days in a year
    
    for i in range(365 * years):
        current_date = start_date + timedelta(days=i)
        day_of_year = current_date.timetuple().tm_yday
        
        # Simulate seasonal fluctuation
        energy = base_absorbed + amplitude * math.cos(2 * math.pi * (day_of_year - 3) / period)
        
        # Add some random noise
        noise = (math.sin(i * 0.1) * 0.5) + (math.cos(i * 0.5) * 0.2)
        
        data.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "absorbed_energy": round(energy + noise, 3), # Petawatts
            "albedo": round(0.30 + (0.01 * math.sin(i * 0.05)), 4)
        })
        
    return data
