from cifparse.functions.field import extract_field

from .base import Base
from .widths import w_con


class Continuation(Base):
    cont_rec_no: int
    application: str
    notes: str

    def __init__(self):
        # [TODO]: Update to `enroute_waypoint_continuations`. Skipping for now so as to avoid breaking changes for this update.
        super().__init__("waypoint_continuations")
        self.cont_rec_no = None
        self.application = None
        self.notes = None

    def __repr__(self):
        return f"{self.__class__.__name__}: {self.waypoint_id}, {self.notes}"

    def from_line(self, line: str) -> "Continuation":
        super().from_line(line)
        self.cont_rec_no = extract_field(line, w_con.cont_rec_no)
        self.application = extract_field(line, w_con.application)
        self.notes = extract_field(line, w_con.notes)
        return self

    def ordered_fields(self) -> list:
        result = []
        result.extend(super().ordered_leading())
        result.extend(
            [
                "cont_rec_no",
                "application",
                "notes",
            ]
        )
        result.extend(super().ordered_trailing())
        return result
