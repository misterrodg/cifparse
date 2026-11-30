from abc import ABC
from typing import Any

from .sub_type import SubType


class RecordBase(ABC):
    _sub_type_attrs: tuple[SubType]
    primary: Any
    continuation: list[Any]
    combined: list[Any]
    callsign: list[Any]
    extension: list[Any]
    limitation: list[Any]
    narrative: list[Any]
    time: list[Any]
    nar_time: list[Any]
    se_time: list[Any]
    planning: list[Any]
    planning_continuation: list[Any]
    simulation: list[Any]
    procedure: list[Any]

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if "_sub_type_attrs" not in cls.__dict__:
            raise TypeError(
                f"{cls.__name__} must define a '_sub_type_attrs' class attribute."
            )
        valid = {st.value for st in SubType}
        for name in cls._sub_type_attrs:
            if name not in valid:
                raise TypeError(
                    f"{cls.__name__}._sub_type_attrs: {name!r} is not a valid SubType."
                )

    def __repr__(self) -> str:
        parts = []
        for i, name in enumerate(self._sub_type_attrs):
            val = getattr(self, name, None)
            if not val:
                continue
            prefix = ": " if i == 0 else ", "
            suffix = "{{...}}" if not isinstance(val, list) else "[...]"
            parts.append(f"{prefix}{name}: {suffix}")
        return f"\n{self.__class__.__name__}{''.join(parts)}"

    def has_primary(self) -> bool:
        return self.primary is not None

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
