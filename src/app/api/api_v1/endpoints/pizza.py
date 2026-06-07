from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from src.app.api.depends.database import get_session
from src.app.api.depends.services.pizza_service import get_pizza_service
from src.app.core.config import settings
from src.app.schemas.pizza import PizzaResponse, PizzaCreate, PizzaMenuResponse
from src.app.services.pizza_service import PizzaService


router = APIRouter(
    prefix=settings.api_v1_cfg.pizza,
)


@router.get(
    "/",
    response_model=list[PizzaMenuResponse],
    status_code=status.HTTP_200_OK,
)
async def get_all_pizza(
    service: Annotated[
        PizzaService,
        Depends(get_pizza_service),
    ],
    session: Annotated[
        AsyncSession,
        Depends(get_session)
    ],
) -> list[PizzaMenuResponse]:
    return await service.get_all_pizza(
        session=session,
    )


@router.post(
    "/",
    response_model=PizzaResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_pizza(
    service: Annotated[
        PizzaService,
        Depends(get_pizza_service),
    ],
    session: Annotated[
        AsyncSession,
        Depends(get_session)
    ],
    data: PizzaCreate,
) -> PizzaResponse:
    return await service.create_pizza(
        session=session,
        data=data,
    )