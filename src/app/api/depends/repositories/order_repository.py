from src.app.repositories.order_repository import OrderRepository


def get_order_repository() -> OrderRepository:
    return OrderRepository()