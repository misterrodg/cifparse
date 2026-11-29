from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .heli_procedure.primary import Primary
from .heli_procedure.continuation import Continuation
from .heli_procedure.simulation import Simulation
from .heli_procedure.planning import Planning
from .heli_procedure.planning_continuation import PlanningContinuation
from .heli_procedure.widths import w_pri, w_con, w_sim, w_pla

class HeliProcedure(RecordBase):
    primary: Primary | None
    continuation: list[Continuation]
    simulation: list[Simulation]
    planning: list[Planning]
    planning_continuation: list[PlanningContinuation]

    def __init__(self, heli_procedure_partition: list[str]):
        self.primary = None
        self.continuation = []
        self.simulation = []
        self.planning = []
        self.planning_continuation = []

        was_last_planning = False
        for line in heli_procedure_partition:
            cont_rec_no = extract_field(line, w_pri.cont_rec_no)
            if cont_rec_no in [0, 1]:
                primary = Primary()
                self.primary = primary.from_line(line)
                was_last_planning = False
                continue
            else:
                application = extract_field(line, w_con.application)
                if application in [a_type.STANDARD, a_type.EXTENSION]:
                    continuation = Continuation()
                    self.continuation.append(continuation.from_line(line))
                    was_last_planning = False
                    continue
                application = extract_field(line, w_sim.application)
                if application == a_type.SIMULATION:
                    simulation = Simulation()
                    self.simulation.append(simulation.from_line(line))
                    was_last_planning = False
                    continue
                application = extract_field(line, w_pla.application)
                if application == a_type.PLANNING:
                    planning = Planning()
                    self.planning.append(planning.from_line(line))
                    was_last_planning = True
                    continue
                if was_last_planning:
                    planning_continuation = PlanningContinuation()
                    self.planning_continuation.append(
                        planning_continuation.from_line(line)
                    )
                    was_last_planning = False
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        con = ", continuation: [...]" if self.continuation else ""
        sim = ", simulation: [...]" if self.simulation else ""
        pla = ", planning: [...]" if self.planning else ""
        plc = ", planning_continuation: [...]" if self.planning_continuation else ""
        return f"\n{self.__class__.__name__}{pri}{con}{sim}{pla}{plc}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "continuation": [item.to_dict() for item in self.continuation],
            "simulation": [item.to_dict() for item in self.simulation],
            "planning": [item.to_dict() for item in self.planning],
            "planning_continuation": [
                item.to_dict() for item in self.planning_continuation
            ],
        }
