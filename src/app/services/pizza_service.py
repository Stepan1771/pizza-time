from sqlalchemy.ext.asyncio import AsyncSession

from src.app.repositories.pizza_repository import PizzaRepository
from src.app.schemas.pizza import PizzaCreate, PizzaResponse, PizzaMenuResponse


class PizzaService:
    def __init__(
            self,
            pizza_repository: PizzaRepository,
    ):
        self.pizza_repository = pizza_repository

    async def get_all_pizza(
            self,
            session: AsyncSession,
    ) -> list[PizzaMenuResponse]:
        pizza_menu = await self.pizza_repository.get_all(session=session)
        return [
            PizzaMenuResponse.model_validate(pizza)
            for pizza in pizza_menu
        ]

    async def create_pizza(
            self,
            session: AsyncSession,
            data: PizzaCreate,
    ) -> PizzaResponse:
        pizza = await self.pizza_repository.create_pizza(
            session=session,
            data=data,
        )
        await session.commit()
        return PizzaResponse(
            id=pizza.id,
            name=pizza.name,
            price=pizza.price,
            message="Пицца успешно создан!",
        )