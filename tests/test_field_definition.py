"""Tests for FieldDefinition NamedTuple."""

from cifparse.functions.record import field_52, field_512
from cifparse.records.field_definition import FieldDefinition


class TestFieldDefinition:
    def test_construction(self) -> None:
        fd = FieldDefinition(0, 5, field_52)
        assert fd.start == 0
        assert fd.end == 5
        assert fd.parser is field_52

    def test_namedtuple_unpack(self) -> None:
        fd = FieldDefinition(10, 15, field_512)
        start, end, parser = fd
        assert start == 10
        assert end == 15
        assert parser is field_512

    def test_extract_field_via_definition(self) -> None:
        """A FieldDefinition should work when used with extract_field."""
        from cifparse.functions.field import extract_field

        fd = FieldDefinition(0, 1, field_52)
        result = extract_field("S   AS       N04E150", fd)
        assert result == "S"
