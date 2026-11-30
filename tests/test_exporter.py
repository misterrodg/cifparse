"""Tests for DatabaseExporter in cifparse.exporter."""

import sqlite3
import os
import tempfile

from cifparse.exporter import DatabaseExporter
from cifparse.header import HeaderInfo


class TestValidityRecord:
    def test_ordered_fields(self) -> None:
        from cifparse.exporter import _ValidityRecord

        v = _ValidityRecord("2607", "2026-07-09", "2026-08-06")
        assert v.ordered_fields() == ["cycle_id", "valid_from", "valid_to"]
        assert v.table_name == "validity"


class TestDatabaseExporter:
    def test_export_empty_sections(self) -> None:
        """Exporting with no sections should still create a valid DB."""
        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db_path = f.name

        try:
            header = HeaderInfo("2607", "2026-07-09", "2026-08-06")
            DatabaseExporter.export(db_path, [], header)

            conn = sqlite3.connect(db_path)
            cur = conn.cursor()

            # validity table should exist even with no sections
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='validity'"
            )
            assert cur.fetchone() is not None

            cur.execute("SELECT cycle_id, valid_from, valid_to FROM validity")
            row = cur.fetchone()
            assert row == ("2607", "2026-07-09", "2026-08-06")
            conn.close()
        finally:
            os.unlink(db_path)

    def test_export_with_sections(self, airport_lines: list[str]) -> None:
        """Export a RecordCollection section to a DB."""
        from cifparse.records.collection import RecordCollection
        from cifparse.records.airports import Airport
        from cifparse.records.sub_type import SubType

        coll = RecordCollection(
            airport_lines,
            record_cls=Airport,
            partition_key=(0, 21),
            sub_type_codes=(
                SubType.PRIMARY,
                SubType.CONTINUATION,
                SubType.PLANNING,
                SubType.PLANNING_CONTINUATION,
            ),
            label="Airports",
        )

        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db_path = f.name

        try:
            header = HeaderInfo("2607", "2026-07-09", "2026-08-06")
            DatabaseExporter.export(
                db_path, [("_airports", coll)], header
            )

            conn = sqlite3.connect(db_path)
            cur = conn.cursor()

            # Check airports table exists and has data
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='airports'"
            )
            assert cur.fetchone() is not None

            cur.execute("SELECT COUNT(*) FROM airports")
            assert cur.fetchone()[0] > 0

            # Check validity table
            cur.execute("SELECT cycle_id FROM validity")
            assert cur.fetchone() == ("2607",)

            conn.close()
        finally:
            os.unlink(db_path)

    def test_export_overwrites_existing(self, airport_lines: list[str]) -> None:
        """Exporting to an existing file should overwrite it."""
        from cifparse.records.collection import RecordCollection
        from cifparse.records.airports import Airport
        from cifparse.records.sub_type import SubType

        coll = RecordCollection(
            airport_lines,
            record_cls=Airport,
            partition_key=(0, 21),
            sub_type_codes=(SubType.PRIMARY,),
            label="Airports",
        )

        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db_path = f.name

        try:
            # First export
            DatabaseExporter.export(db_path, [("_airports", coll)])
            # Second export should succeed (overwrites)
            DatabaseExporter.export(db_path, [("_airports", coll)])

            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM airports")
            assert cur.fetchone()[0] > 0
            conn.close()
        finally:
            os.unlink(db_path)
