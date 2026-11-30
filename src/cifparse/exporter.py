from sqlite3 import Connection, Cursor
from typing import Protocol

from .export.sqlite_builder import SQLiteSchemaBuilder as sql_builder
from .header import HeaderInfo
from .records.table_base import TableBase

import os


class _Exportable(Protocol):
    def to_db(self, cursor: Cursor) -> None: ...


class _ValidityRecord(TableBase):
    """Lightweight TableBase carrying cycle metadata, for export into a
    ``validity`` table alongside the ARINC record tables."""

    cycle_id: str
    valid_from: str
    valid_to: str

    def __init__(self, cycle_id: str, valid_from: str, valid_to: str):
        super().__init__("validity")
        self.cycle_id = cycle_id
        self.valid_from = valid_from
        self.valid_to = valid_to

    def ordered_fields(self) -> list[str]:
        return ["cycle_id", "valid_from", "valid_to"]


class DatabaseExporter:
    @staticmethod
    def export(
        db_file_path: str,
        sections: list[tuple[str, _Exportable | None]],
        header: HeaderInfo | None = None,
    ) -> None:
        if os.path.exists(db_file_path):
            os.remove(db_file_path)

        connection = Connection(db_file_path)
        cursor = connection.cursor()

        if header:
            validity = _ValidityRecord(
                header.cycle_id, header.effective_from, header.effective_to
            )
            sql_builder.process_table(cursor, [validity])

        for _, collection in sections:
            if collection is not None:
                collection.to_db(cursor)

        connection.commit()
        connection.close()
