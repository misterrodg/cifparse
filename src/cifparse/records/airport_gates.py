from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .airport_gate.primary import Primary
from .airport_gate.continuation import Continuation
from .airport_gate.widths import w_pri, w_con

class Gate(RecordBase):
    primary: Primary | None
    continuation: list[Continuation]

    def __init__(self, gate_partition: list[str]):
        self.primary = None
        self.continuation = []

        for line in gate_partition:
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

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        con = ", continuation: [...]" if self.continuation else ""
        return f"\n{self.__class__.__name__}{pri}{con}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "continuation": [item.to_dict() for item in self.continuation],
        }
