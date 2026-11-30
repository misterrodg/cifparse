from .primary import Primary


class PlanningContinuation(Primary):
    def __init__(self):
        # [TODO]: Update to `enroute_waypoint_planning_continuations`. Skipping for now so as to avoid breaking changes for this update.
        super().__init__("waypoint_planning_continuations")

    def __repr__(self):
        return f"{self.__class__.__name__}: {self.waypoint_id}"

    def from_line(self, line: str) -> "PlanningContinuation":
        super().from_line(line)
        return self

    def ordered_fields(self) -> list:
        return super().ordered_fields()
