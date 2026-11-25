from typing import Callable


def extract_field(
    line: str,
    field_definition: tuple[int, int, Callable],
    supplemental_data: str | None = None,
) -> (
    str
    | int
    | float
    | bool
    | tuple[bool, int]
    | tuple[bool, float]
    | tuple[None, None]
    | None
):
    start, end, func = field_definition
    field_data = line[start:end]
    if supplemental_data:
        return func(field_data, supplemental_data)
    return func(field_data)
