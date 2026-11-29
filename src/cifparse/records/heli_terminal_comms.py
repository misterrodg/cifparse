from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .heli_terminal_comm.primary import Primary
from .heli_terminal_comm.continuation import Continuation
from .heli_terminal_comm.time import Time
from .heli_terminal_comm.widths import w_pri, w_con, w_tim

class HeliTerminalComm(RecordBase):
    primary: Primary | None
    continuation: list[Continuation]
    time: list[Time]

    def __init__(self, heli_terminal_comm_partition: list[str]):
        self.primary = None
        self.continuation = []
        self.time = []

        for line in heli_terminal_comm_partition:
            cont_rec_no = extract_field(line, w_pri.cont_rec_no)
            if cont_rec_no in [0, 1]:
                primary = Primary()
                self.primary = primary.from_line(line)
                continue
            else:
                application = extract_field(line, w_con.application)
                if application in [a_type.STANDARD, a_type.EXTENSION]:
                    continuation = Continuation()
                    self.continuation.append(continuation.from_line(line))
                    continue
                application = extract_field(line, w_tim.application)
                if application == a_type.TIME:
                    time = Time()
                    self.time.append(time.from_line(line))
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        con = ", continuation: [...]" if self.continuation else ""
        tim = ", time: [...]" if self.time else ""
        return f"\n{self.__class__.__name__}{pri}{con}{tim}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "continuation": [item.to_dict() for item in self.continuation],
            "time": [item.to_dict() for item in self.time],
        }
