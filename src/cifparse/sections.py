from .records._section_registry import _SECTIONS

import logging

logger = logging.getLogger(__name__)

_SECTION_CODE = 4
# Sub-code position varies: enroute=5, terminal=12
_SUB_CODE_DEFAULT = 5
_SUB_CODE_POS = {"H": 12, "P": 12}


class Sections:
    def __init__(self, lines: list[str]):
        self._buckets: dict[str, list[str]] = {}
        self.header = ""
        self.header_lines = []

        route = {}
        for entry in _SECTIONS:
            pos = _SUB_CODE_POS.get(entry.section, _SUB_CODE_DEFAULT)
            for sc in (entry.sub_code, *entry.merge_sub_codes):
                route[(entry.section), sc] = entry.attr_name

        for line in lines:
            if line.startswith("HDR"):
                self.header_lines.append(line)
                if line.startswith("HDR04"):
                    self.header = line
            else:
                section = line[_SECTION_CODE]
                pos = _SUB_CODE_POS.get(section, _SUB_CODE_DEFAULT)
                key = route.get((section, line[pos]))
                if key:
                    self._buckets.setdefault(key, []).append(line)

    def get_header_lines(self) -> list[str]:
        return self.header_lines

    def get_header(self) -> str:
        return self.header

    def get_lines(self, attr_name: str) -> list[str]:
        return self._buckets.get(attr_name, [])
