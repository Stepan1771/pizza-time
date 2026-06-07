from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from src.app.api import api_router
from src.app.core.config import settings
from src.app.database.db import engine
from src.app.models.base import Base


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("База данных подключена")

    yield

    await engine.dispose()
    print("Соединение с БД закрыто")


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_cfg.PROJECT_NAME,
        lifespan=lifespan,
    )
    app.include_router(api_router)
    return app


app = create_app()


if __name__ == "__main__":
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
    )