"""Regression tests for EnrouteWaypoint record parsing."""

from cifparse.records.enroute_waypoints import EnrouteWaypoint
from cifparse.records.enroute_waypoint.primary import Primary
from cifparse.functions.records import partition


class TestEnrouteWaypointPrimary:
    def test_parse_primary_line(self, enroute_waypoint_lines: list[str]) -> None:
        """Parse an enroute waypoint primary line."""
        line = enroute_waypoint_lines[0]
        primary = Primary()
        primary.from_line(line)

        # Should have waypoint identifier
        assert primary.waypoint_id is not None
        # Should have lat/lon
        assert primary.lat is not None
        assert primary.lon is not None
        # Should have mag_var
        assert primary.mag_var is not None

    def test_primary_to_dict(self, enroute_waypoint_lines: list[str]) -> None:
        primary = Primary()
        primary.from_line(enroute_waypoint_lines[0])
        d = primary.to_dict()
        assert d.get("waypoint_id") is not None
        assert isinstance(d.get("lat"), float)

    def test_all_lines_parse(self, enroute_waypoint_lines: list[str]) -> None:
        for line in enroute_waypoint_lines:
            primary = Primary()
            primary.from_line(line)
            d = primary.to_dict()
            assert d.get("waypoint_id") is not None


class TestEnrouteWaypointCollection:
    def test_partition_and_parse(self, enroute_waypoint_lines: list[str]) -> None:
        groups = partition(enroute_waypoint_lines, 0, 21)
        assert len(groups) > 0

        for group in groups:
            wp = EnrouteWaypoint(group)
            assert wp.primary is not None
            assert wp.has_primary()
