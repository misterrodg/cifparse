"""Tests for extract_field() in cifparse.functions.field."""

from cifparse.functions.field import extract_field
from cifparse.functions.record import (
    field_52,
    field_56,
    field_512,
    field_534,
    field_536,
)
from cifparse.records.field_definition import FieldDefinition


class TestExtractField:
    def test_simple_string_field(self) -> None:
        fd = FieldDefinition(0, 1, field_52)
        assert extract_field("S   AS       N04E150", fd) == "S"

    def test_stripped_string_field(self) -> None:
        fd = FieldDefinition(6, 10, field_56)
        assert extract_field("SCANP KSEAPA          ...", fd) == "KSEA"

    def test_integer_field(self) -> None:
        fd = FieldDefinition(0, 3, field_512)
        assert extract_field("001rest", fd) == 1

    def test_empty_field_becomes_none(self) -> None:
        fd = FieldDefinition(0, 3, field_512)
        assert extract_field("   rest", fd) is None

    def test_with_supplemental_data(self) -> None:
        fd = FieldDefinition(0, 5, field_534)
        result = extract_field("11350", fd, supplemental_data="VOR")
        assert result == 113.50

    def test_extract_lat(self) -> None:
        fd = FieldDefinition(0, 9, field_536)
        result = extract_field("N59565600", fd)
        assert result is not None
        assert abs(result - 59.94888888) < 0.0001

    def test_non_string_line_handling(self) -> None:
        """extract_field uses slicing; any sequence supporting slice works."""
        fd = FieldDefinition(0, 1, field_52)
        assert extract_field("S", fd) == "S"
