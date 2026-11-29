from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .loc_gs.primary import Primary
from .loc_gs.continuation import Continuation
from .loc_gs.simulation import Simulation
from .loc_gs.widths import w_pri, w_con, w_sim

class LOC_GS(RecordBase):
    primary: Primary | None
    continuation: list[Continuation]
    simulation: list[Simulation]

    def __init__(self, loc_gs_partitioned: list[str]):
        self.primary = None
        self.continuation = []
        self.simulation = []

        for line in loc_gs_partitioned:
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
                application = extract_field(line, w_sim.application)
                if application == a_type.SIMULATION:
                    simulation = Simulation()
                    self.simulation.append(simulation.from_line(line))
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        con = ", continuation: [...]" if self.continuation else ""
        sim = ", simulation: [...]" if self.simulation else ""
        return f"\n{self.__class__.__name__}{pri}{con}{sim}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "continuation": [item.to_dict() for item in self.continuation],
            "simulation": [item.to_dict() for item in self.simulation],
        }
