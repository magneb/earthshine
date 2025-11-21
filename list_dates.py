import asyncio
from app.pipeline.client import NasaClient

async def main():
    client = NasaClient()
    try:
        response = await client.client.get(f"{client.base_url}/all")
        dates = response.json()
        print("Available dates (first 10):")
        for d in dates[:10]:
            print(d['date'])
    finally:
        await client.close()

if __name__ == "__main__":
    asyncio.run(main())
