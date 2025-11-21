import asyncio
import os
import logging
from dotenv import load_dotenv
from app.pipeline.client import NasaClient
from app.db import Database
from app.pipeline.physics import process_h5
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    load_dotenv()
    
    # Configuration
    db_url = os.getenv("DATABASE_URL", "postgresql://earthshine:password@db:5432/earthshine")
    token = os.getenv("NASA_EARTHDATA_TOKEN")
    
    if not token:
        logger.warning("NASA_EARTHDATA_TOKEN not found. H5 downloads will likely fail.")

    # Initialize components
    db = Database(db_url)
    client = NasaClient(token=token)
    
    try:
        await db.connect()
        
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
        
        # 2. Process each image
        for img in images:
            identifier = img['image'] # e.g., epic_1b_20250715134039
            date_str = img['date']
            
            # Parse date string to datetime object for DB if needed
            img['date'] = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
            
            # Define paths
            filename = f"{identifier}_03.h5" # Assuming version 03
            save_path = os.path.join("data", "images", filename)
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            
            # 3. Download H5 File
            if os.path.exists(save_path):
                logger.info(f"File {filename} already exists. Skipping download.")
                success = True
            else:
                success = await client.download_file(date_str, identifier, save_path)
            
            if success:
                # 4. Run Physics Engine
                logger.info(f"Running physics on {filename}...")
                try:
                    energy_data = process_h5(save_path)
                    logger.info(f"Physics Results: {energy_data}")
                    
                    # Merge results into metadata
                    img['absorbed_energy'] = energy_data['absorbed_energy']
                    img['albedo'] = energy_data['albedo']
                    
                    # 5. Save to DB
                    await db.save_image_metadata(img, save_path)
                    logger.info(f"Saved metadata for {identifier}")
                    
                except Exception as e:
                    logger.error(f"Physics processing failed for {identifier}: {e}")
            else:
                logger.error(f"Skipping processing for {identifier} due to download failure.")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
    finally:
        await db.close()
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
