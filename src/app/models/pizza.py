from decimal import Decimal

from sqlalchemy import String, DECIMAL
from sqlalchemy.orm import Mapped, mapped_column

from src.app.models.base import Base
from src.app.models.mixins.id import IdMixin


class Pizza(Base, IdMixin):
    __tablename__ = "pizzas"

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
    )
    price: Mapped[Decimal] = mapped_column(
        DECIMAL,
        nullable=False,
    )