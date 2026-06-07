from enum import StrEnum


class OrderStatus(StrEnum):
    CREATED = "CREATED"
    COOKING = "COOKING"
    READY = "READY"
    PICKED_UP = "PICKED_UP"