from typing import Annotated

from fastapi import Depends

from src.app.api.depends.repositories.user_repository import get_user_repository
from src.app.repositories.user_repository import UserRepository
from src.app.services.user_service import UserService


def get_user_service(
        user_repository: Annotated[
            UserRepository,
            Depends(get_user_repository),
        ],
) -> UserService:
    return UserService(
        user_repository=user_repository,
    )