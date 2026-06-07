from typing import (
    Any,
    TypeVar,
)

from uuid import UUID

from pydantic import BaseModel

from sqlalchemy import (
    delete,
    insert,
    select,
)

from sqlalchemy.ext.asyncio import AsyncSession


ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class BaseRepository:
    def __init__(
        self,
        model: type[ModelType],
    ):
        self.model = model

    async def get_all(
            self,
            session: AsyncSession,
    ) -> list[ModelType]:
        result = await session.execute(select(self.model))
        return result.scalars().all()

    async def get_by_id(
            self,
            session: AsyncSession,
            obj_id: int,
    ) -> ModelType | None:
        result = await session.execute(
            select(self.model).where(self.model.id == obj_id)
        )
        return result.scalar()

    async def create(
            self,
            session: AsyncSession,
            schema: CreateSchemaType,
    ) -> ModelType:
        result = await session.execute(
            insert(self.model)
            .values(schema.model_dump())
            .returning(self.model)
        )
        return result.scalar()
