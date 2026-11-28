import re

from datetime import datetime, timedelta
from typing import NamedTuple, Self

CYCLE_LENGTH_DAYS = 28


def _verify_date_format(text: str) -> bool:
    pattern = r"^(0[1-9]|[12]\d|3[01]) (JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC) \d{4}$"
    return bool(re.match(pattern, text))


class HeaderInfo(NamedTuple):
    cycle_id: str
    effective_from: str
    effective_to: str

    @classmethod
    def from_line(cls, header_line: str) -> Self | None:
        cycle_id = header_line[80:84]
        if cycle_id.strip() == "":
            return None

        effective_from_str = header_line[96:107]
        if not _verify_date_format(effective_from_str):
            return None

        effective_from_obj = datetime.strptime(effective_from_str, "%d %b %Y")
        effective_from = effective_from_obj.strftime("%Y-%m-%d")
        effective_to_obj = effective_from_obj + timedelta(days=CYCLE_LENGTH_DAYS)
        effective_to = effective_to_obj.strftime("%Y-%m-%d")

        if cycle_id and effective_from and effective_to:
            return cls(cycle_id, effective_from, effective_to)
        return None
