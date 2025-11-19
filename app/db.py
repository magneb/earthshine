import asyncpg
import os
import logging
import json
from typing import Optional

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, url: str):
        self.url = url
        self.pool: Optional[asyncpg.Pool] = None

    async def connect(self):
        logger.info("Connecting to database...")
        self.pool = await asyncpg.create_pool(self.url)
        await self.init_schema()

    async def close(self):
        if self.pool:
            await self.pool.close()

    async def init_schema(self):
        """Initializes the database schema if it doesn't exist."""
        if not self.pool:
            raise RuntimeError("Database not connected")
            
        async with self.pool.acquire() as conn:
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS images (
                    id SERIAL PRIMARY KEY,
                    nasa_id TEXT UNIQUE NOT NULL,
                    date DATE NOT NULL,
                    timestamp TIMESTAMP NOT NULL,
                    centroid_coordinates JSONB,
                    dscovr_j2000_position JSONB,
                    lunar_j2000_position JSONB,
                    sun_j2000_position JSONB,
                    attitude_quaternions JSONB,
                    image_path TEXT,
                    processed BOOLEAN DEFAULT FALSE,
                    absorbed_energy DOUBLE PRECISION,
                    albedo DOUBLE PRECISION,
                    created_at TIMESTAMP DEFAULT NOW()
                );
                
                CREATE INDEX IF NOT EXISTS idx_images_date ON images(date);
                
                ALTER TABLE images ADD COLUMN IF NOT EXISTS absorbed_energy DOUBLE PRECISION;
                ALTER TABLE images ADD COLUMN IF NOT EXISTS albedo DOUBLE PRECISION;
            """)
            logger.info("Schema initialized.")

    async def save_image_metadata(self, metadata: dict, image_path: str):
        if not self.pool:
            raise RuntimeError("Database not connected")

        query = """
            INSERT INTO images (
                nasa_id, date, timestamp, centroid_coordinates, 
                dscovr_j2000_position, lunar_j2000_position, sun_j2000_position, 
                attitude_quaternions, image_path, absorbed_energy, albedo, processed
            ) VALUES (
                $1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11, $12
            ) ON CONFLICT (nasa_id) DO UPDATE SET
                absorbed_energy = EXCLUDED.absorbed_energy,
                albedo = EXCLUDED.albedo,
                processed = EXCLUDED.processed
        """
        
        async with self.pool.acquire() as conn:
            await conn.execute(
                query,
                metadata['identifier'],
                metadata['date'].date() if hasattr(metadata['date'], 'date') else None,
                metadata['date'],
                json.dumps(metadata.get('centroid_coordinates')),
                json.dumps(metadata.get('dscovr_j2000_position')),
                json.dumps(metadata.get('lunar_j2000_position')),
                json.dumps(metadata.get('sun_j2000_position')),
                json.dumps(metadata.get('attitude_quaternions')),
                image_path,
                metadata.get('absorbed_energy'),
                metadata.get('albedo'),
                True # Mark as processed since we have energy data
            )
