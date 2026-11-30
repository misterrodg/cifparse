"""Tests for SQL support functions and SQLiteSchemaBuilder."""

import sqlite3

import pytest

from cifparse.functions.sql import translate_sql_types
from cifparse.export.sqlite_builder import SQLiteSchemaBuilder


class TestTranslateSQLTypes:
    def test_str_maps_text(self) -> None:
        assert translate_sql_types("str") == "TEXT"

    def test_int_maps_integer(self) -> None:
        assert translate_sql_types("int") == "INTEGER"

    def test_float_maps_real(self) -> None:
        assert translate_sql_types("float") == "REAL"

    def test_bool_maps_integer(self) -> None:
        assert translate_sql_types("bool") == "INTEGER"

    def test_unknown_maps_text(self) -> None:
        assert translate_sql_types("unknown") == "TEXT"


class TestSQLiteSchemaBuilder:
    def test_drop_statement(self) -> None:
        stmt = SQLiteSchemaBuilder.drop_statement("airports")
        assert stmt == "DROP TABLE IF EXISTS airports;"

    def test_create_statement(self) -> None:
        fields = ["airport_id", "lat", "lon"]
        hints = {"airport_id": str, "lat": float, "lon": float}
        stmt = SQLiteSchemaBuilder.create_statement("airports", fields, hints)
        assert stmt.startswith("CREATE TABLE airports (")
        assert "airport_id TEXT" in stmt
        assert "lat REAL" in stmt
        assert "lon REAL" in stmt
        assert stmt.endswith(");")

    def test_insert_template(self) -> None:
        stmt = SQLiteSchemaBuilder.insert_template("airports", ["airport_id", "lat"])
        assert stmt == "INSERT INTO airports (airport_id, lat) VALUES (:airport_id, :lat);"

    def test_create_table_and_insert_roundtrip(self) -> None:
        """Create a table, insert data, and read it back — all using the builder."""

        class FakeSchema:
            table_name = "test_table"

            @staticmethod
            def ordered_fields() -> list[str]:
                return ["key", "value"]

            @staticmethod
            def get_fields() -> dict[str, type]:
                return {"key": str, "value": int}

        conn = sqlite3.connect(":memory:")
        cur = conn.cursor()

        SQLiteSchemaBuilder.create_table(cur, FakeSchema)

        insert = SQLiteSchemaBuilder.insert_template("test_table", ["key", "value"])
        cur.execute(insert, {"key": "foo", "value": 42})
        conn.commit()

        cur.execute("SELECT key, value FROM test_table")
        rows = cur.fetchall()
        assert rows == [("foo", 42)]
        conn.close()

    def test_process_table(self) -> None:
        """process_table drops, creates, and inserts in one call."""

        class FakeRecord:
            def __init__(self, name: str, count: int) -> None:
                self.table_name = "things"
                self.name = name
                self.count = count

            def ordered_fields(self) -> list[str]:
                return ["name", "count"]

            def get_fields(self) -> dict[str, type]:
                return {"name": str, "count": int}

            def to_dict(self) -> dict:
                return {"name": self.name, "count": self.count}

        records = [FakeRecord("a", 1), FakeRecord("b", 2)]

        conn = sqlite3.connect(":memory:")
        cur = conn.cursor()
        SQLiteSchemaBuilder.process_table(cur, records)
        conn.commit()

        cur.execute("SELECT name, count FROM things ORDER BY name")
        assert cur.fetchall() == [("a", 1), ("b", 2)]
        conn.close()
