from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pydantic import Field
from pydantic.fields import FieldInfo

from pydantic_jsonld.common import ModelMetaclass as CommonModelMetaclass

if TYPE_CHECKING:
    from pydantic._internal._generics import PydanticGenericMetadata


def _set_default_alias(field_info: Any, default: str) -> Any:
    """Set teh given default alias for the given field."""
    if not isinstance(field_info, FieldInfo):
        return Field(field_info, alias=default)

    if field_info.alias is not None:
        return field_info

    attrs = field_info._attributes_set  # noqa: SLF001
    attrs["alias"] = default
    return Field(**attrs)  # type: ignore[call-overload]


class ModelMetaclass(CommonModelMetaclass):
    """Metaclass for compact JSON-LD models."""

    def __new__(
        mcs,
        cls_name: str,
        bases: tuple[type[Any], ...],
        namespace: dict[str, Any],
        __pydantic_generic_metadata__: PydanticGenericMetadata | None = None,
        __pydantic_reset_parent_namespace__: bool = True,  # noqa: FBT001, FBT002
        _create_model_module: str | None = None,
        **kwargs: Any,
    ) -> type:
        """Wrap __new__ of pydantic ModelMetaclass."""
        if "context" in namespace:
            namespace["context"] = _set_default_alias(namespace["context"], "@context")

        return super().__new__(
            mcs,
            cls_name,
            bases,
            namespace,
            __pydantic_generic_metadata__,
            __pydantic_reset_parent_namespace__,
            _create_model_module,
            **kwargs,
        )
