"""Tests for RecordCollection in cifparse.records.collection."""

from cifparse.records.collection import RecordCollection
from cifparse.records.airports import Airport
from cifparse.records.sub_type import SubType


class TestRecordCollection:
    def test_creates_records_from_partitioned_lines(self, airport_lines: list[str]) -> None:
        """RecordCollection should parse partitioned lines into Airport records."""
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
        assert len(coll.records) > 0
        for rec in coll.records:
            assert isinstance(rec, Airport)
            assert rec.has_primary()

    def test_no_partition_key(self, vhf_navaid_lines: list[str]) -> None:
        """When partition_key is None, each line creates one record."""
        from cifparse.records.vhf_navaids import VHFNavaid

        coll = RecordCollection(
            vhf_navaid_lines[:5],
            record_cls=VHFNavaid,
            partition_key=None,
            sub_type_codes=(SubType.PRIMARY,),
            label="VHF",
        )
        assert len(coll.records) == 5

    def test_to_dict(self, airport_lines: list[str]) -> None:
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
        d = coll.to_dict()
        assert isinstance(d, list)
        assert len(d) == len(coll.records)
        assert "primary" in d[0]

    def test_empty_lines_produces_empty_collection(self) -> None:
        coll = RecordCollection(
            [],
            record_cls=Airport,
            partition_key=(0, 21),
            sub_type_codes=(SubType.PRIMARY,),
        )
        assert coll.records == []

    def test_to_db_writes_to_sqlite(self, airport_lines: list[str]) -> None:
        """to_db should write primary records into an in-memory sqlite DB."""
        import sqlite3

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

        conn = sqlite3.connect(":memory:")
        cur = conn.cursor()
        coll.to_db(cur)
        conn.commit()

        # Verify airports table was created and populated
        cur.execute("SELECT COUNT(*) FROM airports")
        count = cur.fetchone()[0]
        assert count > 0

        # Verify we can read back airport IDs
        cur.execute("SELECT airport_id, airport_name FROM airports LIMIT 1")
        row = cur.fetchone()
        assert row is not None
        assert row[0] is not None

        conn.close()
