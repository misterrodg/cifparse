from .record_base import RecordBase

from .alternate_record.primary import Primary

class AlternateRecord(RecordBase):
    _sub_type_attrs: tuple = (
        "primary",
    )
    primary: Primary | None

    def __init__(self, alternate_record_line: str):
        self.primary = None

        primary = Primary()
        self.primary = primary.from_line(alternate_record_line)

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        return f"\n{self.__class__.__name__}{pri}"

