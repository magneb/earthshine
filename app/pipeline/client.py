import asyncio
import logging
import asyncio
import logging
import httpx
from datetime import date, datetime
from typing import List, Dict, Any, Optional
import time

logger = logging.getLogger(__name__)

class NasaClient:
    def __init__(self, token: str = None):
        self.base_url = "https://epic.gsfc.nasa.gov/api/natural"
        self.h5_base_url = "https://asdc.larc.nasa.gov/data/DSCOVR/EPIC/L1B"
        self.token = token
        self.client = httpx.AsyncClient(timeout=30.0)
        self.last_request_time = 0
        self.min_interval = 0.5 # 2 requests per second max

    async def _throttle(self):
        """Ensures we don't exceed the rate limit."""
        current_time = time.time()
        elapsed = current_time - self.last_request_time
        if elapsed < self.min_interval:
            await asyncio.sleep(self.min_interval - elapsed)
        self.last_request_time = time.time()

    async def get_recent_images(self) -> list:
        """Fetches metadata for the most recent available date."""
        await self._throttle()
        try:
            # First get the most recent date
            response = await self.client.get(f"{self.base_url}/all")
            response.raise_for_status()
            dates = response.json()
            if not dates:
                return []
            
            most_recent_date = dates[0]['date'] # Format: YYYY-MM-DD
            logger.info(f"Fetching metadata for date: {most_recent_date}")
            
            # Fetch images for that date
            response = await self.client.get(f"{self.base_url}/date/{most_recent_date}")
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"Failed to fetch recent images: {e}")
            return []

    async def download_file(self, date_str: str, filename: str, save_path: str):
        """
        Downloads the H5 file from NASA ASDC.
        URL Format: https://asdc.larc.nasa.gov/data/DSCOVR/EPIC/L1B/YYYY/MM/filename.h5
        """
        await self._throttle()
        
        # Parse date to build URL path
        # date_str is typically "YYYY-MM-DD HH:MM:SS"
        dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
        year = dt.strftime("%Y")
        month = dt.strftime("%m")
        
        # The filename in metadata is like "epic_1b_20250715134039.png" (or similar base)
        # We need to construct the H5 filename.
        # Usually metadata['image'] = "epic_1b_20250715134039"
        # H5 file is "epic_1b_20250715134039_03.h5" (Version 03 is common)
        # Wait, the metadata 'image' field is just the base name.
        # Let's try to append _03.h5 as a guess, or check if we can find the version.
        # For now, let's assume _03.h5 as seen in the sample.
        
        # Actually, the user provided sample was epic_1b_20250715134039_03.h5
        # The metadata 'image' is likely 'epic_1b_20250715134039'
        
        h5_filename_v3 = f"{filename}_03.h5"
        url_v3 = f"{self.h5_base_url}/{year}/{month}/{h5_filename_v3}"
        
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
            
        logger.info(f"Attempting to download {url_v3} to {save_path}")
        
        try:
            async with self.client.stream("GET", url_v3, headers=headers) as response:
                if response.status_code == 404:
                    logger.warning(f"Version 03 not found for {filename}, trying version 02...")
                    h5_filename_v2 = f"{filename}_02.h5"
                    url_v2 = f"{self.h5_base_url}/{year}/{month}/{h5_filename_v2}"
                    
                    await self._throttle() # Throttle before new request
                    async with self.client.stream("GET", url_v2, headers=headers) as response_v2:
                        response_v2.raise_for_status() # Raise for 4xx/5xx errors
                        with open(save_path, "wb") as f:
                            async for chunk in response_v2.aiter_bytes():
                                f.write(chunk)
                    logger.info(f"Successfully downloaded {save_path} (version 02)")
                    return True
                else:
                    response.raise_for_status() # Raise for 4xx/5xx errors for v3
                    with open(save_path, "wb") as f:
                        async for chunk in response.aiter_bytes():
                            f.write(chunk)
                    logger.info(f"Successfully downloaded {save_path} (version 03)")
                    return True
        except httpx.HTTPStatusError as e:
            logger.error(f"Failed to download file {e.request.url} with status {e.response.status_code}: {e}")
            return False
        except httpx.RequestError as e:
            logger.error(f"Failed to download file {e.request.url} due to network error: {e}")
            return False
        except Exception as e:
            logger.error(f"An unexpected error occurred while downloading file: {e}")
            return False

    async def close(self):
        await self.client.aclose()
