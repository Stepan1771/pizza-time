from typing import Annotated

from fastapi import Depends

from src.app.api.depends.repositories.pizza_repository import get_pizza_repository
from src.app.repositories.pizza_repository import PizzaRepository
from src.app.services.pizza_service import PizzaService


def get_pizza_service(
        pizza_repository: Annotated[
            PizzaRepository,
            Depends(get_pizza_repository),
        ],
) -> PizzaService:
    return PizzaService(
        pizza_repository=pizza_repository,
    )