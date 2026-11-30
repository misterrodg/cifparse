from abc import ABC, abstractmethod

from typing import get_type_hints


class TableBase(ABC):
    table_name: str

    def __init__(self, table_name: str):
        self.table_name = table_name

    @abstractmethod
    def ordered_fields(self) -> list:
        pass

    def to_dict(self) -> dict:
        return {f: getattr(self, f) for f in self.ordered_fields()}

    def get_fields(self) -> dict[str, type]:
        fields = self.ordered_fields()
        result = {}
        hints = get_type_hints(self.__class__)
        for field in fields:
            if field in hints:
                result[field] = hints[field]
        return result
