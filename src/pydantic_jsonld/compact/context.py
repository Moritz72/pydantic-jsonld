from typing import Any, Union

Context = Union[  # noqa: UP007
    str,
    dict[str, Any],
    list[str],
    list[dict[str, Any]],
    list[str | dict[str, Any]],
    None,
]
