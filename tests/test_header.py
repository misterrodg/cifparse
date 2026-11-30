"""Tests for HeaderInfo in cifparse.header."""

import pytest

from cifparse.header import HeaderInfo, _verify_date_format


class TestVerifyDate:
    def test_valid_date(self) -> None:
        assert _verify_date_format("09 JUL 2026") is True

    def test_invalid_day(self) -> None:
        assert _verify_date_format("00 JUL 2026") is False

    def test_invalid_month(self) -> None:
        assert _verify_date_format("09 XYZ 2026") is False

    def test_invalid_year(self) -> None:
        assert _verify_date_format("09 JUL 26") is False


class TestHeaderInfo:
    def test_from_real_line(self, header_lines: list[str]) -> None:
        """Parse header from the real FAACIFP18 HDR04 line."""
        hdr4 = [l for l in header_lines if l.startswith("HDR04")]
        assert hdr4, "No HDR04 line in fixture"
        info = HeaderInfo.from_line(hdr4[0])
        assert info is not None
        assert info.cycle_id == "2607"
        assert info.effective_from == "2026-07-09"

    def test_from_line_blank_id(self) -> None:
        line = (
            "HDR04                                 CODED INSTRUMENT FLIGHT "
            "PROCEDURES VOLUME       EFFECTIVE             "
            "                                     "
        )
        assert HeaderInfo.from_line(line) is None

    def test_effective_to_is_28_days_later(self) -> None:
        """effective_to should be effective_from + 28 days."""
        info = HeaderInfo("2501", "2025-01-23", "2025-02-20")
        assert info.effective_to == "2025-02-20"

    def test_namedtuple_fields(self) -> None:
        info = HeaderInfo("2501", "2025-01-01", "2025-01-29")
        assert info.cycle_id == "2501"
        assert info.effective_from == "2025-01-01"
        assert info.effective_to == "2025-01-29"
