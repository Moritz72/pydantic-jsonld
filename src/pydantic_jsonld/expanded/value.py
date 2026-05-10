from typing import Generic, TypeVar

from pydantic import BaseModel as PydanticBaseModel, ConfigDict, Field as PydanticField

T = TypeVar("T", bool, int, float, str)


class Value(PydanticBaseModel, Generic[T]):
    """Model for a JSON-LD value."""

    model_config = ConfigDict(populate_by_name=True)

    value: T = PydanticField(..., alias="@value")
    type: str | None = PydanticField(None, alias="@type")
    language: str | None = PydanticField(None, alias="@language")
    direction: str | None = PydanticField(None, alias="@direction")
