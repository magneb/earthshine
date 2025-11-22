import asyncio
import os
import logging
import json
from datetime import datetime
from dotenv import load_dotenv
from app.db import Database
from app.pipeline.physics import process_h5

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    load_dotenv()
    
    db_url = os.getenv("DATABASE_URL", "postgresql://earthshine:password@db:5432/earthshine")
    db = Database(db_url)
    
    data_dir = os.path.join("data", "images")
    
    try:
        await db.connect()
        
        # Scan for JSON metadata files
        if not os.path.exists(data_dir):
            logger.warning(f"Data directory {data_dir} does not exist.")
            return

        files = os.listdir(data_dir)
        metadata_files = [f for f in files if f.endswith('.json')]
        
        logger.info(f"Found {len(metadata_files)} metadata files to process.")
        
        for meta_file in metadata_files:
            meta_path = os.path.join(data_dir, meta_file)
            
            with open(meta_path, 'r') as f:
                img = json.load(f)
            
            identifier = img['image']
            date_str = img['date']
            
            # Parse date string to datetime object for DB
            img['date'] = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
            
            # Find corresponding H5 file
            h5_path_v3 = os.path.join(data_dir, f"{identifier}_03.h5")
            h5_path_v2 = os.path.join(data_dir, f"{identifier}_02.h5")
            
            if os.path.exists(h5_path_v3):
                save_path = h5_path_v3
            elif os.path.exists(h5_path_v2):
                save_path = h5_path_v2
            else:
                logger.warning(f"H5 file for {identifier} not found. Skipping.")
                continue
                
            # Run Physics Engine
            logger.info(f"Running physics on {save_path}...")
            try:
                energy_data = process_h5(save_path)
                logger.info(f"Physics Results: {energy_data}")
                
                # Merge results into metadata
                img['absorbed_energy'] = energy_data['absorbed_energy']
                img['albedo'] = energy_data['albedo']
                
                # Merge orientation data
                img['centroid_coordinates'] = energy_data.get('centroid_coordinates')
                img['dscovr_j2000_position'] = energy_data.get('dscovr_j2000_position')
                img['lunar_j2000_position'] = energy_data.get('lunar_j2000_position')
                img['sun_j2000_position'] = energy_data.get('sun_j2000_position')
                img['attitude_quaternions'] = energy_data.get('attitude_quaternions')
                
                # Save to DB
                await db.save_image_metadata(img, save_path)
                logger.info(f"Saved metadata for {identifier} to DB")
                
            except Exception as e:
                logger.error(f"Physics processing failed for {identifier}: {e}")

    except Exception as e:
        logger.error(f"Processing pipeline failed: {e}")
    finally:
        await db.close()

if __name__ == "__main__":
    asyncio.run(main())
