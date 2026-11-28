from cifparse.records.field_definition import FieldDefinition


def extract_field(
    line: str,
    field_definition: FieldDefinition,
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
    start, end, parser = field_definition
    field_data = line[start:end]
    if supplemental_data:
        return parser(field_data, supplemental_data)
    return parser(field_data)
