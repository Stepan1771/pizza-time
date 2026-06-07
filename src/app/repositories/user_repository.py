from sqlalchemy.ext.asyncio import AsyncSession

from src.app.models.user import User
from src.app.repositories.base import BaseRepository
from src.app.schemas.user import UserCreate


class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(model=User)

    async def create_user(
            self,
            session: AsyncSession,
            data: UserCreate,
    ) -> User:
        user = await self.create(
            session=session,
            schema=data,
        )
        return user