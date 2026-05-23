from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pydantic import (
    BaseModel as PydanticBaseModel,
    ConfigDict,
    Field as PydanticField,
    model_serializer,
    model_validator,
)

if TYPE_CHECKING:
    from collections.abc import Callable


class Id(PydanticBaseModel):
    """Model for a JSON-LD ID."""

    model_config = ConfigDict(populate_by_name=True)

    id: str = PydanticField(..., alias="@id")
    type: str | list[str] | None = PydanticField(None, alias="@type")
    index: str | None = PydanticField(None, alias="@index")
    compact: bool = PydanticField(default=False, alias="__compact")

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if isinstance(data, str):
            return {"@id": data, "__compact": True}
        return data

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any]) -> Any:
        """Serialize the given instance."""
        if self.type is None and self.index is None and self.compact:
            return self.id

        data = handler(self)

        if not isinstance(data, dict):
            return data

        data.pop("__compact", None)
        return data
