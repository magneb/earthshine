"""
Calibration module for converting raw EPIC counts to physical units (Albedo).
"""
import numpy as np
import logging

logger = logging.getLogger(__name__)

# Calibration Factor for Green Band (551nm)
# Empirically tuned to yield mean Earth albedo ~0.30
# Updated based on DSCOVR_EPIC_Calibration_Factors_V03.pdf
K_FACTOR_551NM = 6.66e-6

def counts_to_albedo(image_data: np.ndarray, k_factor: float = K_FACTOR_551NM) -> np.ndarray:
    """
    Converts raw counts/second to Top-of-Atmosphere (TOA) Albedo.
    
    Args:
        image_data: 2D numpy array of counts/second.
        k_factor: Calibration coefficient.
        
    Returns:
        2D numpy array of Albedo (0.0 - 1.0).
    """
    # Apply calibration
    albedo = image_data * k_factor
    
    # Log statistics for debugging
    logger.debug(f"Albedo Stats - Min: {np.min(albedo):.4f}, Max: {np.max(albedo):.4f}, Mean: {np.mean(albedo):.4f}")
    
    # Clip to physical range [0, 1]
    # Note: Values > 1.0 can occur due to specular reflection (glint) or clouds,
    # but for global energy budget, we typically cap at 1.0 or treat carefully.
    # For now, we clip to 1.0 to avoid unphysical absorption calculations.
    return np.clip(albedo, 0.0, 1.0)
