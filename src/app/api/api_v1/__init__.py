from fastapi import APIRouter

from .endpoints.user import router as user_router
from .endpoints.pizza import router as pizza_router
from .endpoints.order import router as order_router
from ...core.config import settings


router = APIRouter(
    prefix=settings.api_v1_cfg.v1,
)


router.include_router(user_router)
router.include_router(pizza_router)
router.include_router(order_router)