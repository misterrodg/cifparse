from dataclasses import dataclass, field

from .airports import Airport, Airports
from .airway_markers import AirwayMarker, AirwayMarkers
from .airway_points import AirwayPoint, AirwayPoints
from .airway_restrictions import AirwayRestriction, AirwayRestrictions
from .alternate_records import AlternateRecord, AlternateRecords
from .company_routes import CompanyRoute, CompanyRoutes
from .controlleds import Controlled, Controlleds
from .cruise_tables import CruiseTable, CruiseTables
from .enroute_comms import EnrouteComm, EnrouteComms
from .fir_uirs import FIRUIR, FIRUIRs
from .airport_gates import Gate, Gates
from .flight_plannings import FlightPlanning, FlightPlannings
from .glss import GLS, GLSs
from .heliports import Heliport, Heliports
from .heli_procedures import HeliProcedure, HeliProcedures
from .heli_msas import HeliMSA, HeliMSAs
from .heli_taas import HeliTAA, HeliTAAs
from .heli_terminal_comms import HeliTerminalComm, HeliTerminalComms
from .heli_waypoints import HeliWaypoint, HeliWaypoints
from .holds import Hold, Holds
from .loc_gss import LOC_GS, LOC_GSs
from .mlss import MLS, MLSs
from .msas import MSA, MSAs
from .moras import MORA, MORAs
from .ndb_navaids import NDBNavaid, NDBNavaids
from .path_points import PathPoint, PathPoints
from .preferred_routes import PreferredRoute, PreferredRoutes
from .procedures import ProcedurePoint, ProcedurePoints
from .reference_tables import ReferenceTable, ReferenceTables
from .restrictives import Restrictive, Restrictives
from .runways import Runway, Runways
from .taas import TAA, TAAs
from .terminal_comms import TerminalComm, TerminalComms
from .terminal_markers import TerminalMarker, TerminalMarkers
from .vhf_navaids import VHFNavaid, VHFNavaids
from .waypoints import Waypoint, Waypoints


@dataclass
class SectionEntry:
    section: str
    sub_code: str
    public_name: str
    record_type: type
    aggregate: type
    merge_sub_codes: tuple[str, ...] = ()
    extra_kwargs: dict = field(default_factory=dict)

    # Computed
    attr_name: str = field(init=False, default="")

    def __post_init__(self) -> None:
        self.attr_name = "_" + self.public_name


_SECTIONS = [
    SectionEntry("A", "S", "moras", MORA, MORAs),
    SectionEntry("D", " ", "vhf_navaids", VHFNavaid, VHFNavaids),
    SectionEntry("D", "B", "ndb_navaids", NDBNavaid, NDBNavaids),
    SectionEntry("E", "A", "enroute_waypoints", Waypoint, Waypoints),
    SectionEntry("E", "M", "airway_markers", AirwayMarker, AirwayMarkers),
    SectionEntry("E", "P", "holds", Hold, Holds),
    SectionEntry("E", "R", "airway_points", AirwayPoint, AirwayPoints),
    SectionEntry("E", "T", "preferred_routes", PreferredRoute, PreferredRoutes),
    SectionEntry(
        "E", "U", "airway_restrictions", AirwayRestriction, AirwayRestrictions
    ),
    SectionEntry("E", "V", "enroute_comms", EnrouteComm, EnrouteComms),
    SectionEntry("H", "A", "heliports", Heliport, Heliports),
    SectionEntry("H", "C", "heli_terminal_waypoints", HeliWaypoint, HeliWaypoints),
    SectionEntry(
        "H", "D", "heli_procedures", HeliProcedure, HeliProcedures, ("E", "F")
    ),
    SectionEntry("H", "K", "heli_taas", HeliTAA, HeliTAAs),
    SectionEntry("H", "S", "heli_msas", HeliMSA, HeliMSAs),
    SectionEntry("H", "V", "heli_terminal_comms", HeliTerminalComm, HeliTerminalComms),
    SectionEntry("P", "A", "airports", Airport, Airports),
    SectionEntry("P", "B", "gates", Gate, Gates),
    SectionEntry(
        "P",
        "C",
        "terminal_waypoints",
        Waypoint,
        Waypoints,
        extra_kwargs={"is_terminal": True},
    ),
    SectionEntry("P", "D", "procedures", ProcedurePoint, ProcedurePoints, ("E", "F")),
    SectionEntry("P", "G", "runways", Runway, Runways),
    SectionEntry("P", "I", "loc_gss", LOC_GS, LOC_GSs),
    SectionEntry("P", "K", "taas", TAA, TAAs),
    SectionEntry("P", "L", "mlss", MLS, MLSs),
    SectionEntry("P", "M", "terminal_markers", TerminalMarker, TerminalMarkers),
    SectionEntry("P", "P", "path_points", PathPoint, PathPoints),
    SectionEntry("P", "R", "flight_plannings", FlightPlanning, FlightPlannings),
    SectionEntry("P", "S", "msas", MSA, MSAs),
    SectionEntry("P", "T", "glss", GLS, GLSs),
    SectionEntry("P", "V", "terminal_comms", TerminalComm, TerminalComms),
    SectionEntry("R", " ", "company_routes", CompanyRoute, CompanyRoutes),
    SectionEntry("R", "A", "alternate_records", AlternateRecord, AlternateRecords),
    SectionEntry("T", "C", "cruise_tables", CruiseTable, CruiseTables),
    SectionEntry("T", "G", "reference_tables", ReferenceTable, ReferenceTables),
    SectionEntry("U", "C", "controlleds", Controlled, Controlleds),
    SectionEntry("U", "F", "fir_uirs", FIRUIR, FIRUIRs),
    SectionEntry("U", "R", "restrictives", Restrictive, Restrictives),
]
