from sqlalchemy.ext.asyncio import AsyncSession

from src.app.repositories.user_repository import UserRepository
from src.app.schemas.user import UserCreate, UserResponse


class UserService:
    def __init__(
            self,
            user_repository: UserRepository,
    ):
        self.user_repository = user_repository

    async def create_user(
            self,
            session: AsyncSession,
            data: UserCreate,
    ) -> UserResponse:
        user = await self.user_repository.create_user(
            session=session,
            data=data,
        )
        await session.commit()
        return UserResponse(
            id=user.id,
            name=user.name,
            message="Пользователь успешно создан!",
        )