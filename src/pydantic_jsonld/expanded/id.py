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

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if not isinstance(data, dict):
            return data

        data = dict(data)
        type_data = data.get("@type")

        if isinstance(type_data, list) and len(type_data) == 1:
            data["@type"] = type_data[0]

        return data

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any]) -> Any:
        """Serialize the given instance."""
        data = handler(self)

        if not isinstance(data, dict):
            return data

        type_data = data.get("@type")

        if isinstance(type_data, str):
            data["@type"] = [type_data]

        return data
