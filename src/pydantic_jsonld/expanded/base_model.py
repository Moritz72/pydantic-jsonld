from __future__ import annotations

from collections.abc import Mapping
from functools import cache
from typing import TYPE_CHECKING, Any, Literal, TypeAlias, Union

from pydantic import (
    BaseModel as PydanticBaseModel,
    ConfigDict,
    model_serializer,
    model_validator,
)
from pydantic.alias_generators import to_camel

from pydantic_jsonld.common import ModelMetaclass
from pydantic_jsonld.common.utils import is_list_field

if TYPE_CHECKING:
    from collections.abc import Callable

    from pydantic.fields import FieldInfo

IncEx: TypeAlias = (
    set[int]
    | set[str]
    | Mapping[int, Union["IncEx", bool]]
    | Mapping[str, Union["IncEx", bool]]
)


class BaseModel(PydanticBaseModel, metaclass=ModelMetaclass):
    """Model for expanded JSON-LD data based on pydantic BaseModel."""

    model_config = ConfigDict(populate_by_name=True, alias_generator=to_camel)

    @classmethod
    @cache
    def _non_list_fields(cls) -> dict[str, FieldInfo]:
        """Return a dictionary of all fields that are allowed to be lists."""
        return {
            name: field
            for name, field in cls.model_fields.items()
            if not is_list_field(field)
        }

    @model_validator(mode="before")
    @classmethod
    def _deserialize(cls, data: Any) -> Any:
        """Deserialize the given JSON-LD data."""
        if isinstance(data, list):
            data = data[0]

        if not isinstance(data, dict):
            return data
        data = dict(data)

        for name, field in cls._non_list_fields().items():
            value = data.get(field.validation_alias or name)
            if isinstance(value, list):
                data[field.validation_alias or name] = value[0]

        return data

    @model_serializer(mode="wrap")
    def _serialize(self, handler: Callable[[Any], Any]) -> Any:
        """Serialize the given instance."""
        data = handler(self)

        for name, field in self._non_list_fields().items():
            value = data.get(field.serialization_alias or name)
            if value is not None and not isinstance(value, list):
                data[field.serialization_alias or name] = [value]

        return [data]

    if TYPE_CHECKING:

        def model_dump(  # type: ignore[override]  # noqa: PLR0913
            self,
            *,
            mode: Literal["json", "python"] | str = "python",  # noqa: PYI051
            include: IncEx | None = None,
            exclude: IncEx | None = None,
            context: Any | None = None,
            by_alias: bool | None = None,
            exclude_unset: bool = False,
            exclude_defaults: bool = False,
            exclude_none: bool = False,
            exclude_computed_fields: bool = False,
            round_trip: bool = False,
            warnings: bool | Literal["none", "warn", "error"] = True,
            fallback: Callable[[Any], Any] | None = None,
            serialize_as_any: bool = False,
            polymorphic_serialization: bool | None = None,
        ) -> list[Any]:
            """Wrap mode_dump form pydantic."""
