"""
Geometry module for calculating Earth-Sun distances and solar power interception.
"""
import numpy as np
import math
from datetime import datetime
from .constants import SOLAR_CONSTANT_GSC, AU_KM, EARTH_RADIUS_KM

def get_earth_sun_distance_au(date: datetime) -> float:
    """
    Calculates the approximate Earth-Sun distance in AU for a given date.
    Uses a simple approximation based on day of year.
    
    Args:
        date: datetime object.
        
    Returns:
        Distance in Astronomical Units (AU).
    """
    day_of_year = date.timetuple().tm_yday
    # Approximate formula: d = 1 - 0.01672 * cos(0.9856 * (day - 4))
    # 0.01672 is Earth's eccentricity.
    # Perihelion is approx Jan 4th.
    return 1.0 - 0.01672 * math.cos(math.radians(0.9856 * (day_of_year - 4)))

def calculate_solar_irradiance(distance_au: float) -> float:
    """
    Calculates Solar Irradiance (W/m^2) at the given distance.
    Inverse square law: S = S0 * (1/d^2)
    
    Args:
        distance_au: Distance from Sun in AU.
        
    Returns:
        Irradiance in W/m^2.
    """
    return SOLAR_CONSTANT_GSC * (1.0 / (distance_au ** 2))

def calculate_intercepted_power_pw(distance_au: float) -> float:
    """
    Calculates the total solar power intercepted by the Earth disk (Cross-section).
    P = Irradiance * Area
    Area = pi * R_earth^2
    
    Args:
        distance_au: Distance from Sun in AU.
        
    Returns:
        Power in Petawatts (PW).
    """
    irradiance = calculate_solar_irradiance(distance_au) # W/m^2
    
    # Earth Cross-sectional Area in m^2
    # Radius in km -> m: * 1000
    area_m2 = math.pi * ((EARTH_RADIUS_KM * 1000.0) ** 2)
    
    total_watts = irradiance * area_m2
    
    # Convert to Petawatts (1 PW = 10^15 W)
    return total_watts / 1.0e15
