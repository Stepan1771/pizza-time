from typing import Annotated

from fastapi import Depends

from src.app.api.depends.repositories.order_repository import get_order_repository
from src.app.repositories.order_repository import OrderRepository
from src.app.services.order_service import OrderService


def get_order_service(
        order_repository: Annotated[
            OrderRepository,
            Depends(get_order_repository),
        ],
) -> OrderService:
    return OrderService(
        order_repository=order_repository,
    )