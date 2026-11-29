from cifparse.functions.field import extract_field

from .restriction_type import RestrictionType as r_table
from .restriction_base import RestrictionBase

from .airway_restriction.alt_exc_primary import AltExcPrimary
from .airway_restriction.alt_exc_continuation import AltExcContinuation
from .airway_restriction.cruise_primary import CruisePrimary
from .airway_restriction.cruise_continuation import CruiseContinuation
from .airway_restriction.closure_primary import ClosurePrimary
from .airway_restriction.note_primary import NotePrimary
from .airway_restriction.note_continuation import NoteContinuation
from .airway_restriction.widths import w_aex, w_cru, w_clo, w_not

class AirwayRestriction(RestrictionBase):
    alt_exc_primary: AltExcPrimary
    alt_exc_continuation: list[AltExcContinuation]
    cruise_primary: CruisePrimary
    cruise_continuation: list[CruiseContinuation]
    closure_primary: ClosurePrimary
    # No Closure Continuations
    note_primary: NotePrimary
    note_continuation: list[NoteContinuation]

    def __init__(self, airway_restriction_partition: list[str]):
        self.alt_exc_primary = None
        self.alt_exc_continuation = []
        self.cruise_primary = None
        self.cruise_continuation = []
        self.closure_primary = None
        self.note_primary = None
        self.note_continuation = []

        for line in airway_restriction_partition:
            rest_type = extract_field(line, w_aex.rest_type)
            if rest_type == r_table.ALTITUDE_EXCLUSION:
                cont_rec_no = extract_field(line, w_aex.cont_rec_no)
                if cont_rec_no in [0, 1]:
                    alt_exc_primary = AltExcPrimary()
                    self.alt_exc_primary = alt_exc_primary.from_line(line)
                    continue
                else:
                    alt_exc_continuation = AltExcContinuation()
                    self.alt_exc_continuation.append(
                        alt_exc_continuation.from_line(line)
                    )
                    continue
            if rest_type == r_table.CRUISING_TABLE:
                cont_rec_no = extract_field(line, w_cru.cont_rec_no)
                if cont_rec_no in [0, 1]:
                    cruise_primary = CruisePrimary()
                    self.cruise_primary = cruise_primary.from_line(line)
                    continue
                else:
                    cruise_continuation = CruiseContinuation()
                    self.cruise_continuation.append(cruise_continuation.from_line(line))
                    continue
            if rest_type == r_table.SEASONAL_RESTRICTION:
                cont_rec_no = extract_field(line, w_clo.cont_rec_no)
                if cont_rec_no in [0, 1]:
                    closure_primary = ClosurePrimary()
                    self.closure_primary = closure_primary.from_line(line)
                    continue
            if rest_type == r_table.NOTE_RESTRICTION:
                cont_rec_no = extract_field(line, w_not.cont_rec_no)
                if cont_rec_no in [0, 1]:
                    note_primary = NotePrimary()
                    self.note_primary = note_primary.from_line(line)
                    continue
                else:
                    note_continuation = NoteContinuation()
                    self.note_continuation.append(note_continuation.from_line(line))
                    continue

    def __repr__(self):
        alt_pri = ": alt_exc_primary: {{...}}" if self.alt_exc_primary else ""
        alt_con = ", alt_exc_continuation: [...]" if self.alt_exc_continuation else ""
        cru_pri = ": cruise_primary: {{...}}" if self.cruise_primary else ""
        cru_con = ", cruise_continuation: [...]" if self.cruise_continuation else ""
        clo_pri = ": closure_primary: {{...}}" if self.closure_primary else ""
        not_pri = ": note_primary: {{...}}" if self.note_primary else ""
        not_con = ", note_continuation: [...]" if self.note_continuation else ""
        return f"\n{self.__class__.__name__}{alt_pri}{alt_con}{cru_pri}{cru_con}{clo_pri}{not_pri}{not_con}"

    def to_dict(self) -> dict:
        return {
            "alt_exc_primary": self.alt_exc_primary.to_dict(),
            "alt_exc_continuation": [
                item.to_dict() for item in self.alt_exc_continuation
            ],
            "cruise_primary": self.cruise_primary.to_dict(),
            "cruise_continuation": [
                item.to_dict() for item in self.cruise_continuation
            ],
            "closure_primary": self.closure_primary.to_dict(),
            "note_primary": self.note_primary.to_dict(),
            "note_continuation": [item.to_dict() for item in self.note_continuation],
        }
