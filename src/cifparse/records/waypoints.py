from cifparse.functions.field import extract_field

from .appl_type import ApplicationType as a_type
from .record_base import RecordBase

from .waypoint.primary import Primary
from .waypoint.continuation import Continuation
from .waypoint.planning import Planning
from .waypoint.planning_continuation import PlanningContinuation
from .waypoint.widths import w_pri, w_con, w_pla

class Waypoint(RecordBase):
    primary: Primary | None
    continuation: list[Continuation]
    planning: list[Planning]
    planning_continuation: list[PlanningContinuation]
    is_terminal: bool

    def __init__(self, waypoint_partition: list[str], is_terminal: bool = False):
        self.primary = None
        self.continuation = []
        self.planning = []
        self.planning_continuation = []
        self.is_terminal = is_terminal

        was_last_planning = False
        for line in waypoint_partition:
            cont_rec_no = extract_field(line, w_pri.cont_rec_no)
            if cont_rec_no in [0, 1]:
                primary = Primary(self.is_terminal)
                self.primary = primary.from_line(line)
                was_last_planning = False
                continue
            else:
                application = extract_field(line, w_con.application)
                if application in [a_type.STANDARD, a_type.EXTENSION]:
                    continuation = Continuation(self.is_terminal)
                    self.continuation.append(continuation.from_line(line))
                    was_last_planning = False
                    continue
                application = extract_field(line, w_pla.application)
                if application == a_type.PLANNING:
                    planning = Planning(self.is_terminal)
                    self.planning.append(planning.from_line(line))
                    was_last_planning = True
                    continue
                if was_last_planning:
                    planning_continuation = PlanningContinuation(self.is_terminal)
                    self.planning_continuation.append(
                        planning_continuation.from_line(line)
                    )
                    was_last_planning = False
                    continue

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        con = ", continuation: [...]" if self.continuation else ""
        pla = ", planning: [...]" if self.planning else ""
        plc = ", planning_continuation: [...]" if self.planning_continuation else ""
        return f"\n{self.__class__.__name__}{pri}{con}{pla}{plc}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
            "continuation": [item.to_dict() for item in self.continuation],
            "planning": [item.to_dict() for item in self.planning],
            "planning_continuation": [
                item.to_dict() for item in self.planning_continuation
            ],
        }
