from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .enroute_comm.primary import Primary
from .enroute_comm.combined import Combined
from .enroute_comm.time import Time
from .enroute_comm.widths import w_pri, w_com, w_tim

class EnrouteComm(RecordBase):
    primary: Primary | None
    combined: list[Combined]
    time: list[Time]

    def __init__(self, enroute_comm_partition: list[str]):
        self.primary = None
        self.combined = []
        self.time = []

        for line in enroute_comm_partition:
            cont_rec_no = extract_field(line, w_pri.cont_rec_no)
            if cont_rec_no in [0, 1]:
                primary = Primary()
                self.primary = primary.from_line(line)
                continue
            else:
                application = extract_field(line, w_com.application)
                if application == a_type.COMBINED:
                    combined = Combined()
                    self.combined.append(combined.from_line(line))
                    continue
                application = extract_field(line, w_tim.application)
                if application == a_type.TIME:
                    time = Time()
                    self.time.append(time.from_line(line))
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        com = ", combined: [...]" if self.combined else ""
        tim = ", time: [...]" if self.time else ""
        return f"\n{self.__class__.__name__}{pri}{com}{tim}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "combined": [item.to_dict() for item in self.combined],
            "time": [item.to_dict() for item in self.time],
        }
