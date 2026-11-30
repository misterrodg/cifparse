"""Regression tests for Runway record parsing."""

from cifparse.records.runways import Runway
from cifparse.records.runway.primary import Primary
from cifparse.functions.records import partition


class TestRunwayPrimary:
    def test_parse_single_runway(self, runway_lines: list[str]) -> None:
        """Parse a real runway primary line."""
        line = runway_lines[0]
        primary = Primary()
        primary.from_line(line)

        # SCANP 00ANPAGRW03    0045170305 N59052000W156275000 ...
        assert primary.airport_id == "00AN"
        assert primary.runway_id == "RW03"
        assert primary.length == 4517
        assert primary.width == 60
        assert abs(primary.lat - 59.08888) < 0.01
        assert abs(primary.lon + 156.46250) < 0.01  # West is negative

    def test_runway_ordered_fields(self) -> None:
        primary = Primary()
        fields = primary.ordered_fields()
        assert "runway_id" in fields
        assert "length" in fields
        assert "bearing" in fields
        assert "true" in fields
        assert "width" in fields

    def test_all_runway_lines_parse(self, runway_lines: list[str]) -> None:
        for line in runway_lines:
            primary = Primary()
            primary.from_line(line)
            d = primary.to_dict()
            assert d.get("airport_id") is not None
            assert d.get("runway_id") is not None


class TestRunwayCollection:
    def test_partition_and_parse(self, runway_lines: list[str]) -> None:
        groups = partition(runway_lines, 0, 21)
        assert len(groups) > 0

        for group in groups:
            rwy = Runway(group)
            assert rwy.primary is not None
            assert rwy.has_primary()
