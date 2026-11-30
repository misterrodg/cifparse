"""Shared test fixtures for cifparse."""

from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


def _read_lines(filename: str) -> list[str]:
    """Read a fixture file, stripping trailing newlines."""
    path = FIXTURES_DIR / filename
    if not path.exists():
        pytest.skip(f"Fixture file {filename} not found")
    return [line.rstrip("\n\r") for line in path.read_text().splitlines() if line.strip()]


@pytest.fixture(scope="session")
def fixture_dir() -> Path:
    return FIXTURES_DIR


@pytest.fixture(scope="session")
def header_lines() -> list[str]:
    return _read_lines("header.txt")


@pytest.fixture(scope="session")
def airport_lines() -> list[str]:
    return _read_lines("airports_pa.txt")


@pytest.fixture(scope="session")
def runway_lines() -> list[str]:
    return _read_lines("runways_pg.txt")


@pytest.fixture(scope="session")
def path_point_lines() -> list[str]:
    return _read_lines("path_points_pp.txt")


@pytest.fixture(scope="session")
def terminal_waypoint_lines() -> list[str]:
    return _read_lines("terminal_waypoints_pc.txt")


@pytest.fixture(scope="session")
def procedure_lines() -> list[str]:
    return _read_lines("procedures_pd.txt")


@pytest.fixture(scope="session")
def enroute_waypoint_lines() -> list[str]:
    return _read_lines("enroute_waypoints_ea.txt")


@pytest.fixture(scope="session")
def airway_point_lines() -> list[str]:
    return _read_lines("airway_points_er.txt")


@pytest.fixture(scope="session")
def vhf_navaid_lines() -> list[str]:
    return _read_lines("vhf_navaids_d.txt")


@pytest.fixture(scope="session")
def ndb_navaid_lines() -> list[str]:
    return _read_lines("ndb_navaids_db.txt")


@pytest.fixture(scope="session")
def mora_lines() -> list[str]:
    return _read_lines("moras_as.txt")


@pytest.fixture(scope="session")
def restrictive_lines() -> list[str]:
    return _read_lines("restrictives_ur.txt")
