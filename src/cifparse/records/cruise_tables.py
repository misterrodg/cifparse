from .record_base import RecordBase

from .cruise_table.primary import Primary

class CruiseTable(RecordBase):
    _sub_type_attrs: tuple = (
        "primary",
    )
    primary: Primary | None

    def __init__(self, cruise_table_line: str):
        self.primary = None

        primary = Primary()
        self.primary = primary.from_line(cruise_table_line)

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        return f"\n{self.__class__.__name__}{pri}"

