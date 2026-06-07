from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from src.app.api.depends.database import get_session
from src.app.api.depends.services.user_service import get_user_service
from src.app.core.config import settings
from src.app.schemas.user import UserResponse, UserCreate
from src.app.services.user_service import UserService


router = APIRouter(
    prefix=settings.api_v1_cfg.user,
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_user(
    service: Annotated[
        UserService,
        Depends(get_user_service),
    ],
    session: Annotated[
        AsyncSession,
        Depends(get_session)
    ],
    data: UserCreate,
) -> UserResponse:
    return await service.create_user(
        session=session,
        data=data,
    )