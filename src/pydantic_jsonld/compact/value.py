from __future__ import annotations

from typing import TYPE_CHECKING, Any, Generic, TypeVar

from pydantic import (
    BaseModel as PydanticBaseModel,
    ConfigDict,
    Field as PydanticField,
    model_serializer,
    model_validator,
)

if TYPE_CHECKING:
    from collections.abc import Callable

T = TypeVar("T", bool, int, float, str)


class Value(PydanticBaseModel, Generic[T]):
    """Model for a JSON-LD value."""

    model_config = ConfigDict(populate_by_name=True)

    value: T = PydanticField(..., alias="@value")
    type: str | None = PydanticField(None, alias="@type")
    language: str | None = PydanticField(None, alias="@language")
    direction: str | None = PydanticField(None, alias="@direction")

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if isinstance(data, dict):
            return data
        return {"@value": data}

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any]) -> Any:
        """Serialize the given instance."""
        if self.type is None and self.language is None and self.direction is None:
            return self.value

        return handler(self)
