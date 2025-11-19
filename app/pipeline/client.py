import asyncio
import logging
import httpx
from datetime import date
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

class NasaClient:
    BASE_URL = "https://epic.gsfc.nasa.gov"
    
    def __init__(self, requests_per_minute: int = 30):
        self.delay = 60.0 / requests_per_minute
        self._last_request_time = 0.0
        self.client = httpx.AsyncClient(timeout=30.0)

    async def _throttle(self):
        """Ensures we don't exceed the rate limit."""
        current_time = asyncio.get_running_loop().time()
        time_since_last = current_time - self._last_request_time
        if time_since_last < self.delay:
            wait_time = self.delay - time_since_last
            logger.debug(f"Throttling: Waiting {wait_time:.2f}s")
            await asyncio.sleep(wait_time)
        self._last_request_time = asyncio.get_running_loop().time()

    async def get_recent_images(self) -> List[Dict[str, Any]]:
        """Fetches metadata for the most recent available date."""
        url = f"{self.BASE_URL}/api/natural"
        await self._throttle()
        try:
            response = await self.client.get(url)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"Failed to fetch recent images: {e}")
            return []

    async def get_images_by_date(self, date_obj: date) -> List[Dict[str, Any]]:
        """Fetches image metadata for a specific date."""
        date_str = date_obj.strftime("%Y-%m-%d")
        url = f"{self.BASE_URL}/api/natural/date/{date_str}"
        
        await self._throttle()
        try:
            response = await self.client.get(url)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"Failed to fetch images for {date_str}: {e}")
            return []

    async def get_image_url(self, image_name: str, date_obj: date) -> str:
        """Constructs the URL for the image file (does not fetch content)."""
        # Format: https://epic.gsfc.nasa.gov/archive/natural/2019/05/30/png/epic_1b_20190530011359.png
        year = date_obj.strftime("%Y")
        month = date_obj.strftime("%m")
        day = date_obj.strftime("%d")
        return f"{self.BASE_URL}/archive/natural/{year}/{month}/{day}/png/{image_name}.png"

    async def download_image(self, url: str) -> Optional[bytes]:
        """Downloads the actual image content."""
        await self._throttle()
        try:
            response = await self.client.get(url)
            response.raise_for_status()
            return response.content
        except httpx.HTTPError as e:
            logger.error(f"Failed to download image {url}: {e}")
            return None

    async def close(self):
        await self.client.aclose()
