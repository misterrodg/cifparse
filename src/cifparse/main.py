from .exporter import DatabaseExporter
from .header import HeaderInfo
from .records._section_registry import _SECTIONS, SectionEntry
from .records.collection import RecordCollection
from .sections import Sections
from ._generated_methods import _CIFPMethods

from enum import Enum, auto

import logging
import os

logger = logging.getLogger(__name__)


class _Phase(Enum):
    CREATED = auto()
    PARSED = auto()


class CIFP(_CIFPMethods):
    _phase: _Phase
    _exists: bool
    _file_path: str
    _header_info: HeaderInfo | None

    def __init__(self, path: str) -> None:
        self._phase = _Phase.CREATED
        self._exists = False
        self._file_path = ""
        if os.path.exists(path):
            self._exists = True
            with open(path) as f:
                self._sections = Sections(list(f))

    def parse(self) -> None:
        if self._phase != _Phase.CREATED:
            raise RuntimeError("parse() has already been called")
        if not self._exists:
            return
        for entry in _SECTIONS:
            getattr(self, f"parse_{entry.public_name}")()
        self._phase = _Phase.PARSED

    def to_db(self, db_file_path: str) -> None:
        if not any(hasattr(self, e.attr_name) for e in _SECTIONS):
            raise RuntimeError("Call parse() or parse_*() before to_db()")
        header = HeaderInfo.from_line(self._sections.get_header())
        sections = [
            (entry.attr_name, getattr(self, entry.attr_name, None))
            for entry in _SECTIONS
        ]
        DatabaseExporter.export(db_file_path, sections, header)


def _make_parser(entry: SectionEntry):
    def parser(self) -> None:
        if not self._exists:
            return
        lines = self._sections.get_lines(entry.attr_name)
        if not lines:
            return
        setattr(
            self,
            entry.attr_name,
            RecordCollection(
                lines,
                record_cls=entry.record_type,
                partition_key=entry.partition_key,
                sub_type_codes=entry.sub_type_codes,
                label=entry.full_name,
                after_db_hook=entry.after_db_hook,
                **entry.extra_kwargs,
            ),
        )

    parser.__name__ = f"parse_{entry.public_name}"
    parser.__qualname__ = f"CIFP.parse_{entry.public_name}"
    return parser


for entry in _SECTIONS:
    setattr(CIFP, f"parse_{entry.public_name}", _make_parser(entry))
    if entry.alias:
        alias_parser = _make_parser(entry)
        alias_parser.__name__ = f"parse_{entry.alias}"
        alias_parser.__qualname__ = f"CIFP.parse_{entry.alias}"
        setattr(CIFP, f"parse_{entry.alias}", alias_parser)


def _make_data_getter(entry: SectionEntry):
    def getter(self) -> list:
        if not hasattr(self, entry.attr_name):
            raise RuntimeError(f"Call parse_{entry.public_name}() or parse() first")
        return getattr(self, entry.attr_name).records

    getter.__name__ = f"get_{entry.public_name}"
    getter.__qualname__ = f"CIFP.get_{entry.public_name}"
    getter.__annotations__["return"] = list[entry.record_type]
    return getter


for entry in _SECTIONS:
    setattr(CIFP, f"get_{entry.public_name}", _make_data_getter(entry))
    if entry.alias:
        alias_getter = _make_data_getter(entry)
        alias_getter.__name__ = f"get_{entry.alias}"
        alias_getter.__qualname__ = f"CIFP.get_{entry.alias}"
        setattr(CIFP, f"get_{entry.alias}", alias_getter)
