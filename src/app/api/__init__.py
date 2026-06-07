from fastapi import APIRouter

from .api_v1 import router as router_v1
from ..core.config import settings


api_router = APIRouter(
    prefix=settings.api_cfg.api,
)


api_router.include_router(router_v1)