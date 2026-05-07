from typing import Any, Union

from pydantic.alias_generators import to_camel

Context = Union[
    str,
    dict[str, Any],
    list[str],
    list[dict[str, Any]],
    list[str | dict[str, Any]],
    None,
]


def to_camel_with_context(snake: str) -> str:
    """Wrap to_camel from pydantic to set the correct context alias."""
    if snake == "context":
        return "@context"
    return to_camel(snake)
