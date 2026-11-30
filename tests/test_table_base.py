"""Tests for TableBase ABC in cifparse.records.table_base."""

import pytest

from cifparse.records.table_base import TableBase


class _FakeTable(TableBase):
    """Minimal concrete TableBase for testing."""

    name: str
    value: int

    def __init__(self) -> None:
        super().__init__("fake_table")
        self.name = "test"
        self.value = 42

    def ordered_fields(self) -> list[str]:
        return ["name", "value"]


class TestTableBase:
    def test_table_name(self) -> None:
        t = _FakeTable()
        assert t.table_name == "fake_table"

    def test_to_dict(self) -> None:
        t = _FakeTable()
        d = t.to_dict()
        assert d == {"name": "test", "value": 42}

    def test_get_fields(self) -> None:
        t = _FakeTable()
        fields = t.get_fields()
        assert fields == {"name": str, "value": int}

    def test_abstract_cannot_instantiate(self) -> None:
        with pytest.raises(TypeError):
            TableBase("foo")  # type: ignore[abstract]
