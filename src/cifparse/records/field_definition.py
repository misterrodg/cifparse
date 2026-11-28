from typing import Any, Callable, NamedTuple


class FieldDefinition(NamedTuple):
    start: int
    end: int
    parser: Callable[..., Any]
