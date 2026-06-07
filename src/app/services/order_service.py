import asyncio

from sqlalchemy.ext.asyncio import AsyncSession

from src.app.api.depends.database import get_session
from src.app.constants.order import OrderStatus
from src.app.database.db import AsyncSessionLocal
from src.app.repositories.order_repository import OrderRepository
from src.app.schemas.order import OrderCreate, OrderResponse, GetOrder, GetOrderResponse


class OrderService:
    def __init__(
            self,
            order_repository: OrderRepository,
    ):
        self.order_repository = order_repository

    async def _cooking(
            self,
            order_id: int,
    ):
        async with AsyncSessionLocal() as session:
            print("Start cooking pizza :)")

            order = await self.order_repository.get_by_id(
                session=session,
                obj_id=order_id,
            )
            if order is None:
                print(f"Order {order_id} not found")
                return

            order.status = OrderStatus.COOKING
            await session.commit()

            await asyncio.sleep(5)

            order.status = OrderStatus.READY
            await session.commit()

            print(f"Order {order.id} is ready!")

            return


    async def create_order(
            self,
            session: AsyncSession,
            data: OrderCreate,
    ) -> OrderResponse:
        order = await self.order_repository.create_order(
            session=session,
            data=data,
        )
        await session.commit()

        asyncio.create_task(self._cooking(order_id=order.id))

        return OrderResponse(
            id=order.id,
            user_name=order.user_name,
            pizza_name=order.pizza_name,
            status=order.status,
            message="Заказ успешно создан!",
        )

    async def get_order(
            self,
            session: AsyncSession,
            data: GetOrder,
    ) -> GetOrderResponse:
        order = await self.order_repository.get_by_id(
            session=session,
            obj_id=data.id,
        )

        if order.status == OrderStatus.CREATED:
            return GetOrderResponse(
                id=order.id,
                status=order.status,
                message="Заказ создан, скоро начнем готовить!"
            )

        if order.status == OrderStatus.COOKING:
            return GetOrderResponse(
                id=order.id,
                status=order.status,
                message="Заказ готовится! Немного терпения!"
            )

        if order.status == OrderStatus.PICKED_UP:
            return GetOrderResponse(
                id=order.id,
                status=order.status,
                message="Заказ уже отдан!"
            )

        order.status = OrderStatus.PICKED_UP
        await session.commit()

        return GetOrderResponse(
            id=order.id,
            status=OrderStatus.READY,
            message="Заказ готов, приятного аппетита!"
        )