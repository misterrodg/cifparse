"""Tests for SubType enum."""

from cifparse.records.sub_type import SubType


class TestSubType:
    def test_has_method_primary(self) -> None:
        assert SubType.PRIMARY.has_method == "has_primary"

    def test_has_method_continuation(self) -> None:
        assert SubType.CONTINUATION.has_method == "has_continuation"

    def test_has_method_planning(self) -> None:
        assert SubType.PLANNING.has_method == "has_planning"

    def test_has_method_planning_continuation(self) -> None:
        assert SubType.PLANNING_CONTINUATION.has_method == "has_planning_continuation"

    def test_has_method_simulation(self) -> None:
        assert SubType.SIMULATION.has_method == "has_simulation"

    def test_has_method_limitation(self) -> None:
        assert SubType.LIMITATION.has_method == "has_limitation"

    def test_has_method_combined(self) -> None:
        assert SubType.COMBINED.has_method == "has_combined"

    def test_has_method_time(self) -> None:
        assert SubType.TIME.has_method == "has_time"

    def test_has_method_every_member(self) -> None:
        """Every SubType member must produce a valid has_* method name."""
        for member in SubType:
            assert member.has_method.startswith("has_")
            assert member.has_method == f"has_{member.value}"
