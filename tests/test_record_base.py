"""Tests for RecordBase ABC in cifparse.records.record_base."""

import pytest

from cifparse.records.record_base import RecordBase
from cifparse.records.sub_type import SubType


class _FakeSubRecord:
    """A record-like object with to_dict()."""
    def __init__(self, **kwargs) -> None:
        self.__dict__.update(kwargs)

    def to_dict(self) -> dict:
        return dict(self.__dict__)


class _FakeRecord(RecordBase):
    _sub_type_attrs: tuple = ("primary", "continuation")
    primary: _FakeSubRecord | None
    continuation: list[_FakeSubRecord]

    def __init__(self) -> None:
        self.primary = None
        self.continuation = []


class TestRecordBaseInitSubclass:
    def test_valid_sub_type_attrs(self) -> None:
        """Subclass with valid attributes should be allowed."""

        class _Good(RecordBase):
            _sub_type_attrs = ("primary", "continuation")
            primary: None = None
            continuation: list = []

    def test_missing_sub_type_attrs(self) -> None:
        with pytest.raises(TypeError, match="must define a '_sub_type_attrs'"):

            class _Bad(RecordBase):  # type: ignore[abstract]
                pass

    def test_invalid_attr_name(self) -> None:
        with pytest.raises(TypeError, match="not a valid SubType"):

            class _Bad(RecordBase):
                _sub_type_attrs = ("invalid_attr",)


class TestRecordBaseMethods:
    @pytest.fixture
    def record(self) -> _FakeRecord:
        rec = _FakeRecord()
        rec.primary = _FakeSubRecord(name="SEA")
        rec.continuation = [_FakeSubRecord(notes="test"), _FakeSubRecord(notes="more")]
        return rec

    def test_has_primary_true(self, record: _FakeRecord) -> None:
        assert record.has_primary() is True

    def test_has_primary_false(self) -> None:
        rec = _FakeRecord()
        assert rec.has_primary() is False

    def test_has_continuation_true(self, record: _FakeRecord) -> None:
        assert record.has_continuation() is True

    def test_has_continuation_false_empty(self) -> None:
        rec = _FakeRecord()
        assert rec.has_continuation() is False

    def test_to_dict(self, record: _FakeRecord) -> None:
        d = record.to_dict()
        assert d["primary"] == {"name": "SEA"}
        assert len(d["continuation"]) == 2
        assert d["continuation"][0] == {"notes": "test"}
        assert d["continuation"][1] == {"notes": "more"}

    def test_to_dict_with_none_value(self) -> None:
        rec = _FakeRecord()
        rec.continuation = []
        assert rec.to_dict() == {"continuation": []}

    def test_repr(self, record: _FakeRecord) -> None:
        rep = repr(record)
        assert "primary" in rep
        assert "continuation" in rep
        assert _FakeRecord.__name__ in rep


class TestSubTypeValidation:
    """SubType values that are used by RecordBase must have matching has_* methods."""

    # SubTypes that use direct RecordBase attributes (not custom routing)
    _RECORDBASE_SUBTYPES = {
        SubType.PRIMARY,
        SubType.CONTINUATION,
        SubType.PLANNING,
        SubType.PLANNING_CONTINUATION,
        SubType.SIMULATION,
        SubType.LIMITATION,
        SubType.COMBINED,
        SubType.TIME,
    }

    def test_recordbase_has_expected_has_methods(self) -> None:
        for st in self._RECORDBASE_SUBTYPES:
            method_name = st.has_method
            assert hasattr(RecordBase, method_name), (
                f"RecordBase missing method {method_name} for SubType.{st.name}"
            )
