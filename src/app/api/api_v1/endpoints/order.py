from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from src.app.api.depends.database import get_session
from src.app.api.depends.services.order_service import get_order_service
from src.app.core.config import settings
from src.app.schemas.order import OrderResponse, OrderCreate, GetOrderResponse, GetOrder
from src.app.services.order_service import OrderService


router = APIRouter(
    prefix=settings.api_v1_cfg.order,
)


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_order(
    service: Annotated[
        OrderService,
        Depends(get_order_service),
    ],
    session: Annotated[
        AsyncSession,
        Depends(get_session)
    ],
    data: OrderCreate,
) -> OrderResponse:
    return await service.create_order(
        session=session,
        data=data,
    )


@router.post(
    "/get",
    response_model=GetOrderResponse,
    status_code=status.HTTP_200_OK,
)
async def get_order(
    service: Annotated[
        OrderService,
        Depends(get_order_service),
    ],
    session: Annotated[
        AsyncSession,
        Depends(get_session)
    ],
    data: GetOrder,
) -> GetOrderResponse:
    return await service.get_order(
        session=session,
        data=data,
    )