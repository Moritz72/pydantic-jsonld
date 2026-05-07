from typing import Any, Generic, TypeVar

from pydantic import (
    BaseModel as PydanticBaseModel,
    Field as PydanticField,
    model_serializer,
    model_validator,
)

T = TypeVar("T", bool, int, float, str)


class Value(PydanticBaseModel, Generic[T]):
    """Model for a JSON-LD value."""

    value: T = PydanticField(..., alias="@value")
    type: str | None = PydanticField(None, alias="@type")
    language: str | None = PydanticField(None, alias="@language")
    direction: str | None = PydanticField(None, alias="@direction")
    index: str | None = PydanticField(None, alias="@index")

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if isinstance(data, str):
            return {"@value": data}
        return data

    @model_serializer(mode="plain")
    def _serialize(self) -> Any:
        """Serialize the given instance."""
        if self.type is None and self.index is None:
            return self.value

        data: dict[str, Any] = {"@value": self.value}
        if self.type is not None:
            data["@type"] = self.type
        if self.language is not None:
            data["@language"] = self.language
        if self.direction is not None:
            data["@direction"] = self.direction
        if self.index is not None:
            data["@index"] = self.index
        return data
