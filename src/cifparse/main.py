from .records._section_registry import _SECTIONS, SectionEntry
from .exporter import DatabaseExporter
from .header import HeaderInfo
from .sections import Sections


import logging
import os

logger = logging.getLogger(__name__)


class CIFP:
    _exists: bool
    _file_path: str
    _header_info: HeaderInfo | None

    def __init__(self, path: str) -> None:
        self._exists = False
        self._file_path = ""
        if os.path.exists(path):
            self._exists = True
            with open(path) as f:
                self._sections = Sections(list(f))

    def parse(self) -> None:
        if not self._exists:
            return
        for entry in _SECTIONS:
            lines = self._sections.get_lines(entry.attr_name)
            if lines:
                setattr(
                    self, entry.attr_name, entry.aggregate(lines, **entry.extra_kwargs)
                )

    def to_db(self, db_file_path: str) -> None:
        header = HeaderInfo.from_line(self._sections.get_header())
        sections = [
            (entry.attr_name, getattr(self, entry.attr_name, None))
            for entry in _SECTIONS
        ]
        DatabaseExporter.export(db_file_path, sections, header)


def _make_data_getter(entry: SectionEntry):
    def getter(self) -> list:
        return getattr(self, entry.attr_name).records

    getter.__name__ = f"get_{entry.public_name}"
    getter.__qualname__ = f"CIFP.get_{entry.public_name}"
    getter.__annotations__["return"] = list[entry.record_type]
    return getter


for entry in _SECTIONS:
    setattr(CIFP, f"get_{entry.public_name}", _make_data_getter(entry))
