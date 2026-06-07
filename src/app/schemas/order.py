from pydantic import BaseModel, ConfigDict


class OrderBase(BaseModel):
    user_name: str
    pizza_name: str


class OrderCreate(OrderBase):
    pass


class GetOrder(BaseModel):
    id: int


class GetOrderResponse(GetOrder):
    status: str
    message: str

    model_config = ConfigDict(
        from_attributes=True,
    )


class OrderResponse(OrderBase):
    id: int
    status: str
    message: str

    model_config = ConfigDict(
        from_attributes=True,
    )
