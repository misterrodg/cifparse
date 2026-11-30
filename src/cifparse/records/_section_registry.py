from dataclasses import dataclass, field
from typing import Callable

from .airports import Airport
from .airway_markers import AirwayMarker
from .airway_points import AirwayPoint
from .airway_restrictions import AirwayRestriction
from .alternate_records import AlternateRecord
from .company_routes import CompanyRoute
from .controlleds import Controlled
from .cruise_tables import CruiseTable
from .enroute_comms import EnrouteComm
from .enroute_waypoints import EnrouteWaypoint
from .fir_uirs import FIRUIR
from .flight_plannings import FlightPlanning
from .airport_gates import Gate
from .glss import GLS
from .heliports import Heliport
from .heli_procedures import HeliProcedure
from .heli_msas import HeliMSA
from .heli_taas import HeliTAA
from .heli_terminal_comms import HeliTerminalComm
from .heli_terminal_waypoints import HeliTerminalWaypoint
from .holds import Hold
from .loc_gss import LOC_GS
from .mlss import MLS
from .msas import MSA
from .moras import MORA
from .ndb_navaids import NDBNavaid
from .path_points import PathPoint
from .preferred_routes import PreferredRoute
from .procedures import ProcedurePoint
from .reference_tables import ReferenceTable
from .restrictives import Restrictive
from .runways import Runway
from .taas import TAA
from .terminal_comms import TerminalComm
from .terminal_markers import TerminalMarker
from .terminal_waypoints import TerminalWaypoint
from .vhf_navaids import VHFNavaid

from ._hooks import (
    _create_airways_table,
    _create_controlleds_tables,
    _create_heli_procedures_tables,
    _create_procedures_tables,
    _create_restrictives_tables,
)
from .sub_type import SubType

_STD = (SubType.PRIMARY, SubType.CONTINUATION)
_STD_PLAN = (
    SubType.PRIMARY,
    SubType.CONTINUATION,
    SubType.PLANNING,
    SubType.PLANNING_CONTINUATION,
)
_STD_SIM_PLAN = (
    SubType.PRIMARY,
    SubType.CONTINUATION,
    SubType.SIMULATION,
    SubType.PLANNING,
    SubType.PLANNING_CONTINUATION,
)
_STD_TIME = (SubType.PRIMARY, SubType.CONTINUATION, SubType.TIME)
_STD_SIM = (SubType.PRIMARY, SubType.CONTINUATION, SubType.SIMULATION)


@dataclass
class SectionEntry:
    section: str
    sub_code: str
    full_name: str
    public_name: str
    record_type: type
    partition_key: tuple[int, int] | None
    sub_type_codes: tuple[SubType, ...]
    merge_sub_codes: tuple[str, ...] = ()
    alias: str | None = (
        None  # [TODO]: Remove this in the next major version, and add note to readme/migration about change
    )
    extra_kwargs: dict = field(default_factory=dict)
    after_db_hook: Callable | None = None

    attr_name: str = field(init=False)

    def __post_init__(self) -> None:
        self.attr_name = "_" + self.public_name


_SECTIONS: list[SectionEntry] = [
    SectionEntry(
        "A",
        "S",
        "MORAs",
        "moras",
        MORA,
        None,
        (SubType.PRIMARY,),
    ),
    SectionEntry(
        "D",
        " ",
        "VHF Navaids",
        "vhf_navaids",
        VHFNavaid,
        (0, 21),
        (*_STD_SIM_PLAN, SubType.LIMITATION),
    ),
    SectionEntry(
        "D",
        "B",
        "NDB Navaids",
        "ndb_navaids",
        NDBNavaid,
        (0, 21),
        _STD_SIM_PLAN,
    ),
    SectionEntry(
        "E",
        "A",
        "Enroute Waypoints",
        "enroute_waypoints",
        EnrouteWaypoint,
        (0, 21),
        _STD_PLAN,
    ),
    SectionEntry(
        "E",
        "M",
        "Airway Markers",
        "airway_markers",
        AirwayMarker,
        (0, 21),
        _STD,
    ),
    SectionEntry(
        "E",
        "P",
        "Holds",
        "holds",
        Hold,
        (0, 38),
        _STD,
    ),
    SectionEntry(
        "E",
        "R",
        "Airway Points",
        "airway_points",
        AirwayPoint,
        (0, 38),
        _STD_PLAN,
        after_db_hook=_create_airways_table,
    ),
    SectionEntry(
        "E",
        "T",
        "Preferred Routes",
        "preferred_routes",
        PreferredRoute,
        (0, 38),
        _STD_TIME,
    ),
    SectionEntry(
        "E",
        "U",
        "Airway Restrictions",
        "airway_restrictions",
        AirwayRestriction,
        (0, 17),
        (
            SubType.ALT_EXC_PRIMARY,
            SubType.ALT_EXC_CONTINUATION,
            SubType.CRUISE_PRIMARY,
            SubType.CRUISE_CONTINUATION,
            SubType.CLOSURE_PRIMARY,
            SubType.NOTE_PRIMARY,
            SubType.NOTE_CONTINUATION,
        ),
    ),
    SectionEntry(
        "E",
        "V",
        "Enroute Comms",
        "enroute_comms",
        EnrouteComm,
        (0, 55),
        (SubType.PRIMARY, SubType.COMBINED, SubType.TIME),
    ),
    SectionEntry(
        "H",
        "A",
        "Heliports",
        "heliports",
        Heliport,
        (0, 21),
        _STD_PLAN,
    ),
    SectionEntry(
        "H",
        "C",
        "Heli Terminal Waypoints",
        "heli_terminal_waypoints",
        HeliTerminalWaypoint,
        (0, 21),
        _STD_PLAN,
    ),
    SectionEntry(
        "H",
        "D",
        "Heli Procedures",
        "heli_procedures",
        HeliProcedure,
        (0, 38),
        _STD_SIM_PLAN,
        ("E", "F"),
        after_db_hook=_create_heli_procedures_tables,
    ),
    SectionEntry(
        "H",
        "K",
        "Heli TAAs",
        "heli_taas",
        HeliTAA,
        (0, 38),
        _STD,
    ),
    SectionEntry(
        "H",
        "S",
        "Heli MSAs",
        "heli_msas",
        HeliMSA,
        (0, 38),
        _STD,
    ),
    SectionEntry(
        "H",
        "V",
        "Heli Terminal Comms",
        "heli_terminal_comms",
        HeliTerminalComm,
        (0, 25),
        _STD_TIME,
    ),
    SectionEntry(
        "P",
        "A",
        "Airports",
        "airports",
        Airport,
        (0, 21),
        _STD_PLAN,
    ),
    SectionEntry(
        "P",
        "B",
        "Gates",
        "gates",
        Gate,
        (0, 21),
        _STD,
    ),
    SectionEntry(
        "P",
        "C",
        "Terminal Waypoints",
        "terminal_waypoints",
        TerminalWaypoint,
        (0, 21),
        _STD_PLAN,
    ),
    SectionEntry(
        "P",
        "D",
        "Procedures",
        "procedures",
        ProcedurePoint,
        (0, 38),
        _STD_SIM_PLAN,
        ("E", "F"),
        after_db_hook=_create_procedures_tables,
    ),
    SectionEntry(
        "P",
        "G",
        "Runways",
        "runways",
        Runway,
        (0, 21),
        _STD_SIM,
    ),
    SectionEntry(
        "P",
        "I",
        "LOC GS",
        "loc_gss",
        LOC_GS,
        (0, 21),
        _STD_SIM,
    ),
    SectionEntry(
        "P",
        "K",
        "TAAs",
        "taas",
        TAA,
        (0, 38),
        _STD,
    ),
    SectionEntry(
        "P",
        "L",
        "MLSs",
        "mlss",
        MLS,
        (0, 21),
        _STD,
    ),
    SectionEntry(
        "P",
        "M",
        "Terminal Markers",
        "terminal_markers",
        TerminalMarker,
        (0, 21),
        _STD,
    ),
    SectionEntry(
        "P",
        "P",
        "Path Points",
        "path_points",
        PathPoint,
        (0, 26),
        _STD,
    ),
    SectionEntry(
        "P",
        "R",
        "Flight Plannings",
        "flight_plannings",
        FlightPlanning,
        (0, 69),
        _STD_TIME,
    ),
    SectionEntry(
        "P",
        "S",
        "MSAs",
        "msas",
        MSA,
        (6, 23),
        _STD,
    ),
    SectionEntry(
        "P",
        "T",
        "GLSs",
        "glss",
        GLS,
        (0, 21),
        _STD,
    ),
    SectionEntry(
        "P",
        "V",
        "Terminal Comms",
        "terminal_comms",
        TerminalComm,
        (0, 25),
        _STD_TIME,
    ),
    SectionEntry(
        "R",
        " ",
        "Company Routes",
        "company_routes",
        CompanyRoute,
        None,
        (SubType.PRIMARY,),
    ),
    SectionEntry(
        "R",
        "A",
        "Alternate Records",
        "alternate_records",
        AlternateRecord,
        None,
        (SubType.PRIMARY,),
    ),
    SectionEntry(
        "T",
        "C",
        "Cruise Tables",
        "cruise_tables",
        CruiseTable,
        None,
        (SubType.PRIMARY,),
    ),
    SectionEntry(
        "T",
        "G",
        "Reference Tables",
        "reference_tables",
        ReferenceTable,
        (0, 38),
        _STD,
    ),
    SectionEntry(
        "U",
        "C",
        "Controlled Airspace",
        "controlleds",
        Controlled,
        (0, 24),
        (SubType.PRIMARY, SubType.TIME),
        alias="controlled",
        after_db_hook=_create_controlleds_tables,
    ),
    SectionEntry(
        "U",
        "F",
        "FIR/UIRs",
        "fir_uirs",
        FIRUIR,
        (0, 19),
        _STD,
        alias="fir_uir",
    ),
    SectionEntry(
        "U",
        "R",
        "Restrictive Airspace",
        "restrictives",
        Restrictive,
        (0, 24),
        _STD_TIME,
        alias="restrictive",
        after_db_hook=_create_restrictives_tables,
    ),
]
