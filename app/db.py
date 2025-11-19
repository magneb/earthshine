import asyncpg
import os
import logging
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
                    created_at TIMESTAMP DEFAULT NOW()
                );
                
                CREATE INDEX IF NOT EXISTS idx_images_date ON images(date);
            """)
            logger.info("Schema initialized.")

    async def save_image_metadata(self, metadata: dict, image_path: str):
        if not self.pool:
            raise RuntimeError("Database not connected")

        query = """
            INSERT INTO images (
                nasa_id, date, timestamp, centroid_coordinates, 
                dscovr_j2000_position, lunar_j2000_position, sun_j2000_position, 
                attitude_quaternions, image_path
            ) VALUES (
                $1, $2, $3, $4, $5, $6, $7, $8, $9
            ) ON CONFLICT (nasa_id) DO NOTHING
        """
        
        async with self.pool.acquire() as conn:
            await conn.execute(
                query,
                metadata['identifier'],
                metadata['date'].date() if hasattr(metadata['date'], 'date') else None, # Needs parsing
                metadata['date'], # Needs parsing to datetime
                asyncpg.types.Jsonb(metadata.get('centroid_coordinates')),
                asyncpg.types.Jsonb(metadata.get('dscovr_j2000_position')),
                asyncpg.types.Jsonb(metadata.get('lunar_j2000_position')),
                asyncpg.types.Jsonb(metadata.get('sun_j2000_position')),
                asyncpg.types.Jsonb(metadata.get('attitude_quaternions')),
                image_path
            )
