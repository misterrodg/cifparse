from __future__ import annotations

from typing import TYPE_CHECKING, Callable

from cifparse.functions.records import partition
from cifparse.export.sqlite_builder import SQLiteSchemaBuilder as sql_builder

from ._section_registry import SubType

if TYPE_CHECKING:
    from sqlite3 import Cursor

import logging

logger = logging.getLogger(__name__)


class RecordCollection:
    records: list
    _sub_type_codes: tuple[SubType, ...]
    _after_db_hook: Callable[[Cursor], None] | None

    def __init__(
        self,
        lines: list[str],
        *,
        record_cls: type,
        partition_key: tuple[int, int] | None,
        sub_type_codes: tuple[SubType, ...],
        label: str = "",
        after_db_hook: Callable[[Cursor], None] | None = None,
        **extra_kwargs,
    ) -> None:
        logger.info("Parsing %s", label)
        self.records = []
        self._sub_type_codes = sub_type_codes
        self._label = label
        self._after_db_hook = after_db_hook

        if partition_key is None:
            for line in lines:
                self.records.append(record_cls(line, **extra_kwargs))
        else:
            start, end = partition_key
            for group in partition(lines, start, end):
                self.records.append(record_cls(group, **extra_kwargs))

    def to_dict(self) -> list[dict]:
        return [r.to_dict() for r in self.records]

    def to_db(self, db_cursor: Cursor) -> None:
        logger.info("Processing %s", self._label)
        buckets: dict[SubType, list] = {}

        for record in self.records:
            for st in self._sub_type_codes:
                if getattr(record, st.has_method)():
                    items = getattr(record, st.value)
                    buckets.setdefault(st, [])
                    if isinstance(items, list):
                        buckets[st].extend(items)
                    else:
                        buckets[st].append(items)

        for st, bucket in buckets.items():
            if bucket:
                sql_builder.process_table(db_cursor, bucket)
                if st is SubType.PRIMARY and self._after_db_hook is not None:
                    self._after_db_hook(db_cursor)
