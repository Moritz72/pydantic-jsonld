from typing import Any

from pydantic import (
    BaseModel as PydanticBaseModel,
    Field as PydanticField,
    model_serializer,
    model_validator,
)


class Id(PydanticBaseModel):
    """Model for a JSON-LD ID."""

    id: str = PydanticField(..., alias="@id")
    type: str | None = PydanticField(None, alias="@type")
    index: str | None = PydanticField(None, alias="@index")

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if isinstance(data, str):
            return {"@id": data}
        return data

    @model_serializer(mode="plain")
    def _serialize(self) -> Any:
        """Serialize the given instance."""
        if self.type is None and self.index is None:
            return self.id

        data = {"@id": self.id}
        if self.type is not None:
            data["@type"] = self.type
        if self.index is not None:
            data["@index"] = self.index
        return data
