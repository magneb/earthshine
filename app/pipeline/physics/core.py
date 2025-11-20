"""
Core physics engine logic.
Orchestrates H5 reading, calibration, geometry calculations, and energy integration.
"""
import h5py
import numpy as np
import logging
import re
from datetime import datetime
from .calibration import counts_to_albedo
from .geometry import get_earth_sun_distance_au, calculate_intercepted_power_pw

logger = logging.getLogger(__name__)

def extract_date_from_filename(file_path: str) -> datetime:
    """
    Extracts date from filename (e.g., epic_1b_20250715134039_03.h5).
    """
    # Match YYYYMMDDHHMMSS
    match = re.search(r'(\d{14})', file_path)
    if match:
        date_str = match.group(1)
        return datetime.strptime(date_str, "%Y%m%d%H%M%S")
    else:
        # Fallback to now if parsing fails (shouldn't happen with standard files)
        logger.warning(f"Could not parse date from {file_path}, using current time.")
        return datetime.now()

def process_h5(file_path: str) -> dict:
    """
    Processes an EPIC L1B H5 file to estimate Earth's absorbed energy.
    
    Args:
        file_path: Path to the .h5 file.
        
    Returns:
        dict: {"absorbed_energy": float (PW), "albedo": float (0-1)}
    """
    try:
        # 1. Extract Date and Calculate Geometry
        date = extract_date_from_filename(file_path)
        distance_au = get_earth_sun_distance_au(date)
        intercepted_power_pw = calculate_intercepted_power_pw(distance_au)
        
        logger.info(f"Date: {date}, Distance: {distance_au:.4f} AU, Intercepted Power: {intercepted_power_pw:.2f} PW")

        with h5py.File(file_path, 'r') as f:
            # 2. Read Image Data (Green Band 551nm)
            band_name = 'Band551nm'
            if band_name not in f:
                raise ValueError(f"Band {band_name} not found in H5 file.")
                
            image_data = f[f'{band_name}/Image'][:]
            # Handle fill values
            image_data = np.nan_to_num(image_data, nan=0.0, posinf=0.0, neginf=0.0)
            
            # 3. Read Geolocation (Sun Zenith)
            geo_path = f'{band_name}/Geolocation/Earth/SunAngleZenith'
            if geo_path not in f:
                 raise ValueError(f"Geolocation data {geo_path} not found.")
            
            sun_zenith = f[geo_path][:]
            sun_zenith = np.nan_to_num(sun_zenith, nan=90.0, posinf=90.0, neginf=90.0)

            # Read Mask
            mask_path = f'{band_name}/Geolocation/Earth/Mask'
            if mask_path in f:
                mask = f[mask_path][:]
            else:
                logger.warning(f"Mask not found at {mask_path}, assuming all valid.")
                mask = np.ones_like(sun_zenith)
            
            # 4. Calculate Albedo
            albedo_map = counts_to_albedo(image_data)
            
            # 5. Calculate Incident Weighting
            # We need to weight the albedo by the incident solar energy per pixel.
            # Incident ~ cos(Zenith)
            zenith_rad = np.radians(sun_zenith)
            
            # Valid pixels: Mask == 1 AND SunZenith < 90
            illuminated_mask = (sun_zenith < 90.0) & (mask == 1)
            
            incident_weight = np.zeros_like(sun_zenith)
            incident_weight[illuminated_mask] = np.cos(zenith_rad[illuminated_mask])
            
            total_incident_weight = np.sum(incident_weight)
            
            if total_incident_weight == 0:
                logger.warning("Image appears to be dark (Total incident weight is 0).")
                return {"absorbed_energy": 0.0, "albedo": 0.0}
            
            # 6. Calculate Global Average Albedo
            # Weighted average of albedo by incident energy
            # Avg Albedo = Sum(Albedo * Incident) / Sum(Incident)
            weighted_albedo_sum = np.sum(albedo_map * incident_weight)
            avg_albedo = weighted_albedo_sum / total_incident_weight
            
            # 7. Calculate Absorbed Energy
            # Absorbed = Intercepted * (1 - Avg Albedo)
            absorbed_energy_pw = intercepted_power_pw * (1.0 - avg_albedo)
            
            return {
                "absorbed_energy": round(absorbed_energy_pw, 3),
                "albedo": round(avg_albedo, 4)
            }
            
    except Exception as e:
        logger.error(f"Error processing H5 file {file_path}: {e}")
        raise
