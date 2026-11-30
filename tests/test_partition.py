"""Tests for the partition() utility in cifparse.functions.records."""

from cifparse.functions.records import partition, split_lines_by_char


class TestPartition:
    def test_single_group(self) -> None:
        lines = ["ABCDEF", "ABCDEG"]
        groups = partition(lines, 0, 3)
        assert len(groups) == 1
        assert groups[0] == lines

    def test_two_groups(self) -> None:
        lines = ["AA1111", "AA1112", "BB2221"]
        groups = partition(lines, 0, 2)
        assert len(groups) == 2
        assert groups[0] == ["AA1111", "AA1112"]
        assert groups[1] == ["BB2221"]

    def test_three_groups(self) -> None:
        lines = ["AA01", "BB01", "BB02", "CC01", "CC02", "CC03"]
        groups = partition(lines, 0, 2)
        assert len(groups) == 3
        assert len(groups[0]) == 1  # AA
        assert len(groups[1]) == 2  # BB
        assert len(groups[2]) == 3  # CC

    def test_empty_list(self) -> None:
        assert partition([], 0, 3) == []

    def test_single_line(self) -> None:
        assert partition(["ABC"], 0, 3) == [["ABC"]]

    def test_non_adjacent_same_key(self) -> None:
        """Groups are formed by *consecutive* same-key lines.
        Non-adjacent same-key lines form separate groups."""
        lines = ["AA111", "BB222", "AA333"]
        groups = partition(lines, 0, 2)
        assert len(groups) == 3

    def test_key_range_middle_of_line(self) -> None:
        lines = ["xxAAyy1", "xxAAyy2", "xxBByy3"]
        groups = partition(lines, 2, 4)
        assert len(groups) == 2
        assert len(groups[0]) == 2
        assert len(groups[1]) == 1


class TestSplitLinesByChar:
    def test_basic_split(self) -> None:
        lines = ["AA:foo", "AA:bar", "BB:baz"]
        result = split_lines_by_char(lines, (0, 2))
        assert "AA" in result
        assert "BB" in result
        assert len(result["AA"]) == 2
        assert len(result["BB"]) == 1

    def test_preserves_case(self) -> None:
        """Keys are upper-cased."""
        lines = ["aa:foo", "BB:bar"]
        result = split_lines_by_char(lines, (0, 2))
        assert "AA" in result
        assert "BB" in result

    def test_empty_list(self) -> None:
        assert split_lines_by_char([], (0, 1)) == {}
