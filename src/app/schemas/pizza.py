from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class PizzaBase(BaseModel):
    name: str
    price: Decimal


class PizzaCreate(PizzaBase):
    pass


class PizzaResponse(PizzaBase):
    id: int
    message: str

    model_config = ConfigDict(
        from_attributes=True,
    )


class PizzaMenuResponse(PizzaBase):
    model_config = ConfigDict(
        from_attributes=True,
    )