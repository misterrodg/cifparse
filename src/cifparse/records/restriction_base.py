from abc import ABC


class RestrictionBase(ABC):
    def has_alt_exc_primary(self) -> bool:
        return self.alt_exc_primary is not None

    def has_alt_exc_continuation(self) -> bool:
        return self.alt_exc_continuation is not None

    def has_note_primary(self) -> bool:
        return self.note_primary is not None

    def has_note_continuation(self) -> bool:
        return self.note_continuation is not None

    def has_closure_primary(self) -> bool:
        return self.closure_primary is not None

    def has_cruise_primary(self) -> bool:
        return self.cruise_primary is not None

    def has_cruise_continuation(self) -> bool:
        return self.cruise_continuation is not None
