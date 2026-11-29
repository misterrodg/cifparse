from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .controlled.primary import Primary
from .controlled.time import Time
from .controlled.widths import w_pri, w_tim

class Controlled(RecordBase):
    primary: Primary | None
    time: list[Time]

    def __init__(self, record_partitioned: list[str]):
        self.primary = None
        self.time = []

        for line in record_partitioned:
            cont_rec_no = extract_field(line, w_pri.cont_rec_no)
            if cont_rec_no in [0, 1]:
                primary = Primary()
                self.primary = primary.from_line(line)
                continue
            else:
                application = extract_field(line, w_tim.application)
                if application == a_type.TIME:
                    time = Time()
                    self.time.append(time.from_line(line))
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        tim = ", time: [...]" if self.time else ""
        return f"\n{self.__class__.__name__}{pri}{tim}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "time": [item.to_dict() for item in self.time],
        }
