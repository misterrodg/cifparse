from enum import Enum


class SubType(str, Enum):
    """Sub-type attribute names used across ARINC record types.

    Each member corresponds to an attribute on a ``RecordBase`` subclass
    and a matching ``has_<name>()`` method.
    """

    PRIMARY = "primary"
    CONTINUATION = "continuation"
    PLANNING = "planning"
    PLANNING_CONTINUATION = "planning_continuation"
    SIMULATION = "simulation"
    LIMITATION = "limitation"
    COMBINED = "combined"
    TIME = "time"
    ALT_EXC_PRIMARY = "alt_exc_primary"
    ALT_EXC_CONTINUATION = "alt_exc_continuation"
    CRUISE_PRIMARY = "cruise_primary"
    CRUISE_CONTINUATION = "cruise_continuation"
    CLOSURE_PRIMARY = "closure_primary"
    NOTE_PRIMARY = "note_primary"
    NOTE_CONTINUATION = "note_continuation"

    @property
    def has_method(self) -> str:
        """The corresponding ``has_*`` method name, e.g. ``"has_primary"``."""
        return f"has_{self.value}"
