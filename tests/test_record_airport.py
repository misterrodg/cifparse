"""Regression tests for Airport record parsing."""

from cifparse.records.airports import Airport
from cifparse.records.airport.primary import Primary
from cifparse.functions.field import extract_field
from cifparse.records.airport.widths import w_pri, w_con
from cifparse.functions.records import partition


class TestAirportPrimary:
    def test_parse_single_primary_line(self, airport_lines: list[str]) -> None:
        """Parse the first airport primary line from real FAA data."""
        line = airport_lines[0]
        primary = Primary()
        primary.from_line(line)

        # SCANP 00AKPAA        0     025NSN59565600W151413200E013400252  ...
        assert primary.airport_id == "00AK"
        assert primary.airport_region == "PA"
        assert primary.sub_code == "A"
        # Name: "LOWELL FLD" (from position 93-123)
        assert primary.airport_name is not None
        assert "LOWELL" in primary.airport_name

    def test_primary_ordered_fields(self) -> None:
        primary = Primary()
        fields = primary.ordered_fields()
        assert "airport_id" in fields
        assert "lat" in fields
        assert "lon" in fields
        assert "airport_name" in fields

    def test_primary_to_dict(self, airport_lines: list[str]) -> None:
        primary = Primary()
        primary.from_line(airport_lines[0])
        d = primary.to_dict()
        assert isinstance(d, dict)
        assert d["airport_id"] == "00AK"
        assert isinstance(d["lat"], float)
        assert isinstance(d["lon"], float)
        assert isinstance(d["airport_name"], str)

    def test_all_airport_lines_parse(self, airport_lines: list[str]) -> None:
        """Every airport primary line in the fixture should parse without error."""
        for line in airport_lines:
            primary = Primary()
            primary.from_line(line)
            d = primary.to_dict()
            assert d.get("airport_id") is not None


class TestAirportCollection:
    def test_partition_and_parse(self, airport_lines: list[str]) -> None:
        """Group lines by partition key and parse into Airport records."""
        groups = partition(airport_lines, 0, 21)
        assert len(groups) > 0, "Expected at least one partition group"

        airports: list[Airport] = []
        for group in groups:
            airports.append(Airport(group))

        assert len(airports) > 0
        for a in airports:
            assert a.primary is not None
            assert a.has_primary()

    def test_to_dict_output(self, airport_lines: list[str]) -> None:
        """Each Airport record's to_dict should produce a nested structure."""
        groups = partition(airport_lines, 0, 21)
        airport = Airport(groups[0])
        d = airport.to_dict()
        assert isinstance(d, dict)
        assert "primary" in d
