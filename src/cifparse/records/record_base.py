from abc import ABC


class RecordBase(ABC):
    def has_primary(self) -> bool:
        return bool(self.primary)

    def has_continuation(self) -> bool:
        return bool(self.continuation)

    def has_combined(self) -> bool:
        return bool(self.combined)

    def has_callsign(self) -> bool:
        return bool(self.callsign)

    def has_extension(self) -> bool:
        return bool(self.extension)

    def has_limitation(self) -> bool:
        return bool(self.limitation)

    def has_narrative(self) -> bool:
        return bool(self.narrative)

    def has_time(self) -> bool:
        return bool(self.time)

    def has_nar_time(self) -> bool:
        return bool(self.nar_time)

    def has_se_time(self) -> bool:
        return bool(self.se_time)

    def has_planning(self) -> bool:
        return bool(self.planning)

    def has_planning_continuation(self) -> bool:
        return bool(self.planning_continuation)

    def has_simulation(self) -> bool:
        return bool(self.simulation)

    def has_procedure(self) -> bool:
        return bool(self.procedure)
