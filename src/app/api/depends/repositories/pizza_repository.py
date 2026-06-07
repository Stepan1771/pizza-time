from src.app.repositories.pizza_repository import PizzaRepository


def get_pizza_repository() -> PizzaRepository:
    return PizzaRepository()