from sqlite3 import Connection, Cursor
from typing import Protocol

from .records.validity import Validity
from .header import HeaderInfo

import os


class _Exportable(Protocol):
    def to_db(self, cursor: Cursor) -> None: ...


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
            validity = Validity(
                header.cycle_id, header.effective_from, header.effective_to
            )
            validity.to_db(cursor)

        for _, collection in sections:
            if collection is not None:
                collection.to_db(cursor)

        connection.commit()
        connection.close()
