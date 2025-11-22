import asyncio
import os
import logging
import json
from dotenv import load_dotenv
from app.pipeline.client import NasaClient

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    load_dotenv()
    
    token = os.getenv("NASA_EARTHDATA_TOKEN")
    if not token:
        logger.warning("NASA_EARTHDATA_TOKEN not found. H5 downloads will likely fail.")

    client = NasaClient(token=token)
    
    try:
        # 1. Fetch images for 2025-07-14 to fill the gap
        target_dates = ["2025-07-14"]
        images = []
        
        for target_date in target_dates:
            logger.info(f"Fetching metadata for date: {target_date}")
            try:
                response = await client.client.get(f"{client.base_url}/date/{target_date}")
                if response.status_code == 200:
                    daily_images = response.json()
                    logger.info(f"Found {len(daily_images)} images for {target_date}")
                    images.extend(daily_images)
                else:
                    logger.warning(f"Could not fetch images for {target_date}: {response.status_code}")
            except Exception as e:
                logger.error(f"Error fetching metadata for {target_date}: {e}")
        
        logger.info(f"Total images to process: {len(images)}")
        
        # 2. Download H5 File and Save Metadata
        for img in images:
            identifier = img['image']
            date_str = img['date']
            
            # Define paths
            filename = f"{identifier}_03.h5" # Assuming version 03
            save_path = os.path.join("data", "images", filename)
            metadata_path = os.path.join("data", "images", f"{identifier}.json")
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            # Save metadata
            with open(metadata_path, 'w') as f:
                json.dump(img, f, indent=4)
            logger.info(f"Saved metadata to {metadata_path}")

            # Download H5 File
            if os.path.exists(save_path):
                logger.info(f"File {filename} already exists. Skipping download.")
            else:
                await client.download_file(date_str, identifier, save_path)
            
    except Exception as e:
        logger.error(f"Download pipeline failed: {e}")
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
