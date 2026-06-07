from sqlalchemy.ext.asyncio import AsyncSession

from src.app.models.order import Order
from src.app.repositories.base import BaseRepository
from src.app.schemas.order import OrderCreate


class OrderRepository(BaseRepository):
    def __init__(self):
        super().__init__(model=Order)

    async def create_order(
            self,
            session: AsyncSession,
            data: OrderCreate,
    ) -> Order:
        order = await self.create(
            session=session,
            schema=data,
        )
        return order