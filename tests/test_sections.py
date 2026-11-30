"""Tests for the Sections class in cifparse.sections."""

import os

import pytest

from cifparse.sections import Sections


class TestSections:
    def test_header_extraction_from_fixture(self) -> None:
        """Header lines should be detected and stored."""
        fixture = os.path.join(
            os.path.dirname(__file__), "fixtures", "header.txt"
        )
        with open(fixture) as f:
            lines = list(f)

        s = Sections(lines)
        headers = s.get_header_lines()
        assert len(headers) >= 4  # HDR01-HDR04
        assert any("FEDERAL AVIATION" in h for h in headers)

    def test_get_header_line(self) -> None:
        """The HDR04 line should be the effective-date header."""
        fixture = os.path.join(
            os.path.dirname(__file__), "fixtures", "header.txt"
        )
        with open(fixture) as f:
            lines = list(f)

        s = Sections(lines)
        hdr = s.get_header()
        assert hdr.startswith("HDR04")
        assert "09 JUL 2026" in hdr

    def test_buckets_airport_lines(self, airport_lines: list[str]) -> None:
        """Airport lines (P-A) should be bucketed under '_airports'."""
        # Prepend header lines to satisfy Sections
        fixture = os.path.join(
            os.path.dirname(__file__), "fixtures", "header.txt"
        )
        with open(fixture) as f:
            all_lines = list(f) + airport_lines

        s = Sections(all_lines)
        airport_bucket = s.get_lines("_airports")
        assert len(airport_bucket) == len(airport_lines)

    def test_buckets_runway_lines(self, runway_lines: list[str]) -> None:
        fixture = os.path.join(
            os.path.dirname(__file__), "fixtures", "header.txt"
        )
        with open(fixture) as f:
            all_lines = list(f) + runway_lines

        s = Sections(all_lines)
        runway_bucket = s.get_lines("_runways")
        assert len(runway_bucket) == len(runway_lines)

    def test_unknown_attr_returns_empty(self) -> None:
        s = Sections([])
        assert s.get_lines("_nonexistent") == []

    def test_multiple_section_types(self, airport_lines: list[str], runway_lines: list[str]) -> None:
        """Lines from different sections should be correctly separated."""
        fixture = os.path.join(
            os.path.dirname(__file__), "fixtures", "header.txt"
        )
        with open(fixture) as f:
            all_lines = list(f) + airport_lines + runway_lines

        s = Sections(all_lines)
        assert len(s.get_lines("_airports")) == len(airport_lines)
        assert len(s.get_lines("_runways")) == len(runway_lines)
