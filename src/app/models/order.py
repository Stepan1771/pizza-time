from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from src.app.constants.order import OrderStatus
from src.app.models.base import Base
from src.app.models.mixins.id import IdMixin


class Order(Base, IdMixin):
    __tablename__ = "orders"

    user_name: Mapped[str] = mapped_column(
        String,
        ForeignKey("users.name"),
        nullable=False,
    )
    pizza_name: Mapped[str] = mapped_column(
        String,
        ForeignKey("pizzas.name"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=True,
        default=OrderStatus.CREATED,
    )