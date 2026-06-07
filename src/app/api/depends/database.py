from typing import AsyncGenerator

from src.app.database.db import AsyncSessionLocal


async def get_session() -> AsyncGenerator[None, None]:
    async with AsyncSessionLocal() as session:
        yield session