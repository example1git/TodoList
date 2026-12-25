from app.db.session import AsyncSessionLocal
from typing import AsyncGenerator

async def get_db ()->AsyncGenerator:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
           await session.close()