from __future__ import annotations

from functools import cache
from typing import TYPE_CHECKING, Any

from pydantic import (
    BaseModel as PydanticBaseModel,
    ConfigDict,
    SerializationInfo,
    model_serializer,
    model_validator,
)
from pydantic.alias_generators import to_camel

from pydantic_jsonld.common.utils import is_list_field
from pydantic_jsonld.compact.context import Context
from pydantic_jsonld.compact.model_metaclass import ModelMetaclass

if TYPE_CHECKING:
    from collections.abc import Callable

    from pydantic.fields import FieldInfo


class BaseModel(PydanticBaseModel, metaclass=ModelMetaclass):
    """Model for compact JSON-LD data based on pydantic BaseModel."""

    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel)

    context: Context = None

    @classmethod
    @cache
    def _list_fields(cls) -> dict[str, FieldInfo]:
        """Return a dictionary of all fields that are allowed to be lists."""
        return {
            name: field
            for name, field in cls.model_fields.items()
            if is_list_field(field) and field.alias != "@context"
        }

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if not isinstance(data, dict):
            return data
        data = dict(data)

        for name, field in cls._list_fields().items():
            value = data.get(field.validation_alias or name)
            if value is not None and not isinstance(value, list):
                data[field.validation_alias or name] = [value]

        return data

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any], info: SerializationInfo) -> Any:
        """Serialize the given instance."""
        data = handler(self)
        context = info.context

        if isinstance(context, dict) and not context.get("compact_arrays", False):
            return data

        for name, field in self._list_fields().items():
            value = data.get(field.serialization_alias or name)
            if isinstance(value, list) and len(value) == 1:
                data[field.serialization_alias or name] = value[0]

        return data
