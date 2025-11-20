"""
Solar Spectrum module.
Parses ASTM E-490 solar spectral irradiance data and provides interpolation functions.
"""
import pandas as pd
import numpy as np
import logging
import os

logger = logging.getLogger(__name__)

# Path to the E-490 file relative to the app root (assuming app runs from /app)
E490_FILE_PATH = os.path.join(os.path.dirname(__file__), '../../../data/misc/e490_00a_amo.xls')

class SolarSpectrum:
    _instance = None
    _df = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def __init__(self):
        if SolarSpectrum._df is None:
            self._load_data()

    def _load_data(self):
        try:
            # The file is expected to be at data/misc/e490_00a_amo.xls
            # We need to handle potential path issues if running from different contexts
            # But assuming standard docker layout: /app/data/misc/...
            
            # If the relative path doesn't work, try absolute path in Docker
            target_path = E490_FILE_PATH
            if not os.path.exists(target_path):
                target_path = "/app/data/misc/e490_00a_amo.xls"
            
            if not os.path.exists(target_path):
                logger.error(f"E-490 file not found at {target_path}")
                raise FileNotFoundError(f"E-490 file not found at {target_path}")

            logger.info(f"Loading Solar Spectrum from {target_path}")
            df = pd.read_excel(target_path)
            
            # Columns are 'Wavelength, microns' and 'E-490 W/m2/micron'
            # We want Wavelength in nm and Irradiance in W/m2/nm
            
            # Rename columns for clarity (assuming first row is header)
            # The file inspection showed: 'Wavelength, microns', 'E-490 W/m2/micron'
            
            self.wavelengths_nm = df['Wavelength, microns'].values * 1000.0
            # Irradiance conversion: W/m2/micron / 1000 = W/m2/nm
            self.irradiance_w_m2_nm = df['E-490 W/m2/micron'].values / 1000.0
            
            SolarSpectrum._df = df
            logger.info("Solar Spectrum loaded successfully.")
            
        except Exception as e:
            logger.error(f"Failed to load solar spectrum: {e}")
            raise

    def get_irradiance(self, wavelength_nm: float) -> float:
        """
        Returns the solar spectral irradiance (W/m^2/nm) at the given wavelength.
        Performs linear interpolation.
        """
        return float(np.interp(wavelength_nm, self.wavelengths_nm, self.irradiance_w_m2_nm))

def get_solar_irradiance(wavelength_nm: float) -> float:
    """
    Convenience function to get irradiance.
    """
    return SolarSpectrum.get_instance().get_irradiance(wavelength_nm)
