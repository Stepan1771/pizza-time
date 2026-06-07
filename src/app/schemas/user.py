from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    name: str


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    message: str

    model_config = ConfigDict(
        from_attributes=True,
    )