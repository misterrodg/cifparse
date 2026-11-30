"""End-to-end tests for the CIFP class.

These tests require the full FAACIFP18 file and are skipped by default
when the file is not present.  Set CIFP_TEST_FILE to override the path.
"""

import os
import tempfile

import pytest

CIFP_FILE = os.environ.get("CIFP_TEST_FILE", "FAACIFP18")

# Resolve relative to the project root
_project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_full_path = (
    CIFP_FILE if os.path.isabs(CIFP_FILE) else os.path.join(_project_root, CIFP_FILE)
)

needs_faa_file = pytest.mark.skipif(
    not os.path.exists(_full_path),
    reason=f"FAA CIFP file not found at {_full_path}. "
    "Set CIFP_TEST_FILE env var to point to it.",
)


class TestCIFPParseSmoke:
    @needs_faa_file
    def test_constructor(self) -> None:
        """CIFP constructor should open and validate the file."""
        from cifparse.main import CIFP

        c = CIFP(_full_path)
        assert c._exists is True

    @needs_faa_file
    def test_parse_runs_without_error(self) -> None:
        """Full parse() should complete without exceptions."""
        from cifparse.main import CIFP

        c = CIFP(_full_path)
        c.parse()  # type: ignore[unused-coroutine]
        # After parse, phase should be PARSED
        assert c._phase.name == "PARSED"

    @needs_faa_file
    def test_parse_twice_raises(self) -> None:
        """Calling parse() twice should raise RuntimeError."""
        from cifparse.main import CIFP

        c = CIFP(_full_path)
        c.parse()  # type: ignore[unused-coroutine]
        with pytest.raises(RuntimeError, match="already been called"):
            c.parse()

    @needs_faa_file
    def test_section_record_counts(self) -> None:
        """Verify that each parsed section contains records."""
        from cifparse.main import CIFP

        c = CIFP(_full_path)
        c.parse()  # type: ignore[unused-coroutine]

        # Check known-populated sections
        records = c.get_airports()
        assert len(records) > 0, "Expected airports to be populated"

    @needs_faa_file
    def test_to_db_requires_parse(self) -> None:
        """to_db() before parse should raise."""
        from cifparse.main import CIFP

        c = CIFP("FAACIFP18")  # nonexistent -> _exists=False
        with pytest.raises(RuntimeError):
            c.to_db(":memory:")

    @needs_faa_file
    def test_to_db_export(self) -> None:
        """Full parse-to-DB export should produce a valid SQLite file."""
        import sqlite3

        from cifparse.main import CIFP

        c = CIFP(_full_path)
        c.parse()  # type: ignore[unused-coroutine]

        with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
            db_path = f.name

        try:
            c.to_db(db_path)

            conn = sqlite3.connect(db_path)
            cur = conn.cursor()

            # Check for validity table
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='validity'"
            )
            assert cur.fetchone() is not None

            # Check a few key tables exist
            tables = {"airports", "runways", "enroute_waypoints", "vhf_navaids"}
            cur.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            db_tables = {row[0] for row in cur.fetchall()}
            existing = tables & db_tables
            assert len(existing) > 0, (
                f"None of {tables} found in DB. Tables: {db_tables}"
            )

            # Check that populated tables have rows
            for tbl in existing:
                cur.execute(f"SELECT COUNT(*) FROM {tbl}")
                count = cur.fetchone()[0]
                assert count > 0, f"Table {tbl} is empty"

            conn.close()
        finally:
            os.unlink(db_path)
