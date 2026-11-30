from abc import ABC
from typing import Any


class RestrictionBase(ABC):
    _sub_type_attrs: tuple
    alt_exc_primary: Any
    alt_exc_continuation: list[Any]
    note_primary: Any
    note_continuation: list[Any]
    closure_primary: Any
    cruise_primary: Any
    cruise_continuation: list[Any]

    def to_dict(self) -> dict:
        result = {}
        for attr in self._sub_type_attrs:
            val = getattr(self, attr)
            if val is None:
                continue
            if isinstance(val, list):
                result[attr] = [item.to_dict() for item in val]
            else:
                result[attr] = val.to_dict()
        return result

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
