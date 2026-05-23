from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from pydantic._internal._model_construction import (
    ModelMetaclass as PydanticModelMetaclass,
)
from pydantic.aliases import AliasChoices, AliasPath
from pydantic.fields import FieldInfo

from pydantic_jsonld.common.utils import (
    AliasGeneratorUnion,
    get_serialization_alias_from_generator,
    get_validation_alias_from_generator,
)

if TYPE_CHECKING:
    from pydantic._internal._generics import PydanticGenericMetadata


def _try_format_alias(template_string: str, alias: str) -> str:
    """Try formatting the given template string with the given alias."""
    try:
        return template_string.format(__alias=alias)
    except (IndexError, KeyError):
        return template_string


def _apply_template_to_alias_string(template_string: str, alias: str) -> str:
    """Apply the given template string to the given alias string."""
    return _try_format_alias(template_string, alias)


def _apply_template_to_alias_path(template_string: str, alias: AliasPath) -> AliasPath:
    """Apply the given template string to the given alias path."""
    first, *rest = alias.path
    return AliasPath(_try_format_alias(template_string, str(first)), *rest)


def _apply_template_to_alias_choices(
    template_string: str, alias: AliasChoices
) -> AliasChoices:
    """Apply the given template string to the given alias choices."""
    return AliasChoices(
        *[
            _apply_template_to_alias_path(template_string, choice)
            if isinstance(choice, AliasPath)
            else _apply_template_to_alias_string(template_string, choice)
            for choice in alias.choices
        ]
    )


def _apply_template_to_alias(
    template_string: str, alias: str | AliasPath | AliasChoices
) -> str | AliasPath | AliasChoices:
    """Apply the given template string to the given alias."""
    if isinstance(alias, AliasChoices):
        return _apply_template_to_alias_choices(template_string, alias)
    if isinstance(alias, AliasPath):
        return _apply_template_to_alias_path(template_string, alias)
    return _apply_template_to_alias_string(template_string, alias)


class ModelMetaclass(PydanticModelMetaclass):
    """Metaclass for JSON-LD models."""

    @staticmethod
    def _get_alias_generator(
        bases: tuple[type[Any], ...], namespace: dict[str, Any]
    ) -> AliasGeneratorUnion:
        """Return the defined alias generator."""
        model_config = namespace.get("model_config", {})
        if "alias_generator" in model_config:
            return cast("AliasGeneratorUnion", model_config["alias_generator"])

        mro_bases = []
        for base in bases:
            for cls in reversed(base.__mro__):
                if cls not in mro_bases:
                    mro_bases.append(cls)

        for cls in mro_bases:
            model_config = getattr(cls, "model_config", {})
            if "alias_generator" in model_config:
                return cast("AliasGeneratorUnion", model_config["alias_generator"])

        return None

    @staticmethod
    def _get_fields(
        bases: tuple[type[Any], ...], namespace: dict[str, Any]
    ) -> dict[str, FieldInfo]:
        """Return the model fields."""
        if any(hasattr(b, "__pydantic_fields__") for b in bases) is None:
            return {}
        return {
            name: value
            for name, value in list(namespace.items())
            if isinstance(value, FieldInfo)
        }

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
        alias_generator = mcs._get_alias_generator(bases, namespace)
        fields = mcs._get_fields(bases, namespace)

        for name, field in fields.items():
            if isinstance(field.validation_alias, str):
                alias = field.alias or get_validation_alias_from_generator(
                    alias_generator, name
                )
                validation_alias = _apply_template_to_alias(
                    field.validation_alias, alias
                )
                field.validation_alias = validation_alias
                field._attributes_set["validation_alias"] = validation_alias  # noqa: SLF001

            if isinstance(field.serialization_alias, str):
                alias = field.alias or get_serialization_alias_from_generator(
                    alias_generator, name
                )
                serialization_alias = _apply_template_to_alias_string(
                    field.serialization_alias, alias
                )
                field.serialization_alias = serialization_alias
                field._attributes_set["serialization_alias"] = serialization_alias  # noqa: SLF001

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
