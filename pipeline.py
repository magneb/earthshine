import asyncio
import os
import logging
from datetime import datetime, timedelta
from app.pipeline.client import NasaClient
from app.db import Database

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("pipeline")

async def main():
    # Configuration
    db_url = os.getenv("DATABASE_URL", "postgresql://earthshine:password@localhost:5432/earthshine")
    data_dir = "/app/data/images"
    
    os.makedirs(data_dir, exist_ok=True)

    # Initialize components
    client = NasaClient()
    db = Database(url=db_url)
    
    try:
        await db.connect()
        
        logger.info("Fetching most recent images...")
        images = await client.get_recent_images()
        
        if not images:
            logger.warning("No images found.")
            return

        # The API returns the date in the first image, let's log it
        first_date = images[0]['date']
        logger.info(f"Found {len(images)} images for date: {first_date}")
        
        for img_meta in images:
            # Parse date string to datetime object for DB
            # API format: "2024-05-20 00:36:28"
            img_meta['date'] = datetime.strptime(img_meta['date'], "%Y-%m-%d %H:%M:%S")
            
            image_name = img_meta['image']
            file_path = os.path.join(data_dir, f"{image_name}.png")
            
            # Check if file exists
            if not os.path.exists(file_path):
                logger.info(f"Downloading {image_name}...")
                image_url = await client.get_image_url(image_name, img_meta['date'])
                content = await client.download_image(image_url)
                
                if content:
                    with open(file_path, "wb") as f:
                        f.write(content)
                    logger.info(f"Saved {image_name}")
                else:
                    logger.warning(f"Skipping {image_name} due to download failure")
                    continue
            else:
                logger.info(f"File {image_name} already exists.")

            # Save metadata to DB
            await db.save_image_metadata(img_meta, file_path)

    except Exception as e:
        logger.exception("Pipeline failed")
    finally:
        await client.close()
        await db.close()

if __name__ == "__main__":
    asyncio.run(main())
