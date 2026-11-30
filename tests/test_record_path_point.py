"""Regression tests for PathPoint record parsing.

PathPoint is explicitly called out in A15 as a critical path that
should have regression tests.
"""

from cifparse.records.path_points import PathPoint
from cifparse.records.path_point.primary import Primary
from cifparse.records.path_point.continuation import Continuation
from cifparse.functions.records import partition
from cifparse.functions.field import extract_field
from cifparse.records.path_point.widths import w_pri


class TestPathPointPrimary:
    def test_parse_primary_line(self, path_point_lines: list[str]) -> None:
        """Parse a path point primary line from real FAA data."""
        primaries = [
            l
            for l in path_point_lines
            if extract_field(l, w_pri.cont_rec_no) in [0, 1]
        ]
        assert primaries, "No primary lines found in path point fixture"

        primary = Primary()
        primary.from_line(primaries[0])

        assert primary.airport_id is not None
        # PathPoint uses approach_id and surface_id (not runway_id)
        assert primary.approach_id is not None
        assert primary.surface_id is not None
        # Path points have procedure-related fields
        assert primary.gpa is not None

    def test_primary_ordered_fields(self) -> None:
        primary = Primary()
        fields = primary.ordered_fields()
        assert "airport_id" in fields
        assert "approach_id" in fields
        assert "surface_id" in fields
        assert "gpa" in fields
        assert "ltp_lat" in fields

    def test_all_primary_lines_parse(self, path_point_lines: list[str]) -> None:
        """Only primary lines (cont_rec_no 0 or 1) parse via Primary."""
        for line in path_point_lines:
            if extract_field(line, w_pri.cont_rec_no) not in [0, 1]:
                continue  # continuation line — skip
            try:
                primary = Primary()
                primary.from_line(line)
            except Exception as e:
                raise AssertionError(
                    f"Failed to parse path point primary line:\n{line}\n\nError: {e}"
                )


class TestPathPointCollection:
    def test_partition_and_parse(self, path_point_lines: list[str]) -> None:
        """Partition by (0, 26) and parse into PathPoint records."""
        groups = partition(path_point_lines, 0, 26)
        assert len(groups) > 0, "Expected at least one partition group"

        points: list[PathPoint] = []
        for group in groups:
            points.append(PathPoint(group))

        assert len(points) > 0
        for pp in points:
            assert pp.primary is not None
            assert pp.has_primary()

    def test_to_dict(self, path_point_lines: list[str]) -> None:
        groups = partition(path_point_lines, 0, 26)
        pp = PathPoint(groups[0])
        d = pp.to_dict()
        assert isinstance(d, dict)
        assert "primary" in d
