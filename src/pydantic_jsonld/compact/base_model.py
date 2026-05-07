from __future__ import annotations

from functools import cache
from types import UnionType
from typing import TYPE_CHECKING, Any, Union, get_args, get_origin

from pydantic import (
    BaseModel as PydanticBaseModel,
    ConfigDict,
    SerializationInfo,
    model_serializer,
    model_validator,
)

from pydantic_jsonld.common import Context, ModelMetaclass, to_camel_with_context

if TYPE_CHECKING:
    from collections.abc import Callable

    from pydantic.fields import FieldInfo


def _is_list_field(field: FieldInfo) -> bool:
    """Check whether a given field is allowed to be a list."""
    origin = get_origin(field.annotation)

    if origin is None:
        return False
    if origin is Any:
        return True
    if origin is UnionType or origin is Union:
        args = get_args(field.annotation)
        arg_origins = (get_origin(arg) for arg in args)
        return any(
            issubclass(arg_origin, list) or arg_origin is Any
            for arg_origin in arg_origins
            if isinstance(arg_origin, type)
        )
    if isinstance(origin, type):
        return issubclass(origin, list) or origin is Any

    error_message = "ParamSpec in field annotation"
    raise TypeError(error_message)


class BaseModel(PydanticBaseModel, metaclass=ModelMetaclass):
    """Model for JSON-LD data based on pydantic BaseModel."""

    model_config = ConfigDict(alias_generator=to_camel_with_context)

    context: Context = None

    @classmethod
    @cache
    def _list_fields(cls) -> list[FieldInfo]:
        """Return a set of all names of fields that are allowed to be lists."""
        return [field for field in cls.model_fields.values() if _is_list_field(field)]

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        for field in cls._list_fields():
            value = data.get(field.alias)
            if value is not None and not isinstance(value, list):
                data[field.alias] = [value]

        return data

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any], info: SerializationInfo) -> Any:
        """Serialize the given instance."""
        data = handler(self)
        context = info.context

        if not isinstance(context, dict):
            return data

        if context.get("compact_arrays", True):
            for field in self._list_fields():
                value = data.get(field.alias)
                if isinstance(value, list) and len(value) == 1:
                    data[field.alias] = value[0]

        return data
