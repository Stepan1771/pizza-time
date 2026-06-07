from sqlalchemy.ext.asyncio import AsyncSession

from src.app.models.pizza import Pizza
from src.app.repositories.base import BaseRepository
from src.app.schemas.pizza import PizzaCreate


class PizzaRepository(BaseRepository):
    def __init__(self):
        super().__init__(model=Pizza)

    async def create_pizza(
            self,
            session: AsyncSession,
            data: PizzaCreate,
    ) -> Pizza:
        pizza = await self.create(
            session=session,
            schema=data,
        )
        return pizza