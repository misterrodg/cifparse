from dataclasses import dataclass, field

from .airports import Airports
from .airway_markers import AirwayMarkers
from .airway_points import AirwayPoints
from .airway_restrictions import AirwayRestrictions
from .alternate_records import AlternateRecords
from .company_routes import CompanyRoutes
from .controlleds import Controlleds
from .cruise_tables import CruiseTables
from .enroute_comms import EnrouteComms
from .fir_uirs import FIRUIRs
from .airport_gates import Gates
from .flight_plannings import FlightPlannings
from .glss import GLSs
from .heliports import Heliports
from .heli_procedures import HeliProcedures
from .heli_msas import HeliMSAs
from .heli_taas import HeliTAAs
from .heli_terminal_comms import HeliTerminalComms
from .heli_waypoints import HeliWaypoints
from .holds import Holds
from .loc_gss import LOC_GSs
from .mlss import MLSs
from .msas import MSAs
from .moras import MORAs
from .ndb_navaids import NDBNavaids
from .path_points import PathPoints
from .preferred_routes import PreferredRoutes
from .procedures import ProcedurePoints
from .reference_tables import ReferenceTables
from .restrictives import Restrictives
from .runways import Runways
from .taas import TAAs
from .terminal_comms import TerminalComms
from .terminal_markers import TerminalMarkers
from .vhf_navaids import VHFNavaids
from .waypoints import Waypoints


@dataclass
class SectionEntry:
    section: str
    sub_code: str
    attr_name: str
    aggregate: type
    merge_sub_codes: tuple[str, ...] = ()
    extra_kwargs: dict = field(default_factory=dict)


_SECTIONS = [
    SectionEntry("A", "S", "_moras", MORAs),
    SectionEntry("D", " ", "_vhf_navaids", VHFNavaids),
    SectionEntry("D", "B", "_ndb_navaids", NDBNavaids),
    SectionEntry("E", "A", "_enroute_waypoints", Waypoints),
    SectionEntry("E", "M", "_airway_markers", AirwayMarkers),
    SectionEntry("E", "P", "_holds", Holds),
    SectionEntry("E", "R", "_airway_points", AirwayPoints),
    SectionEntry("E", "T", "_preferred_routes", PreferredRoutes),
    SectionEntry("E", "U", "_airway_restrictions", AirwayRestrictions),
    SectionEntry("E", "V", "_enroute_comms", EnrouteComms),
    SectionEntry("H", "A", "_heliports", Heliports),
    SectionEntry("H", "C", "_heli_terminal_waypoints", HeliWaypoints),
    SectionEntry("H", "D", "_heli_procedures", HeliProcedures, ("E", "F")),
    SectionEntry("H", "K", "_heli_taas", HeliTAAs),
    SectionEntry("H", "S", "_heli_msas", HeliMSAs),
    SectionEntry("H", "V", "_heli_terminal_comms", HeliTerminalComms),
    SectionEntry("P", "A", "_airports", Airports),
    SectionEntry("P", "B", "_gates", Gates),
    SectionEntry(
        "P", "C", "_terminal_waypoints", Waypoints, extra_kwargs={"is_terminal": True}
    ),
    SectionEntry("P", "D", "_procedures", ProcedurePoints, ("E", "F")),
    SectionEntry("P", "G", "_runways", Runways),
    SectionEntry("P", "I", "_loc_gss", LOC_GSs),
    SectionEntry("P", "K", "_taas", TAAs),
    SectionEntry("P", "L", "_mlss", MLSs),
    SectionEntry("P", "M", "_terminal_markers", TerminalMarkers),
    SectionEntry("P", "P", "_path_points", PathPoints),
    SectionEntry("P", "R", "_flight_plannings", FlightPlannings),
    SectionEntry("P", "S", "_msas", MSAs),
    SectionEntry("P", "T", "_glss", GLSs),
    SectionEntry("P", "V", "_terminal_comms", TerminalComms),
    SectionEntry("R", " ", "_company_routes", CompanyRoutes),
    SectionEntry("R", "A", "_alternate_records", AlternateRecords),
    SectionEntry("T", "C", "_cruise_tables", CruiseTables),
    SectionEntry("T", "G", "_reference_tables", ReferenceTables),
    SectionEntry("U", "C", "_controlleds", Controlleds),
    SectionEntry("U", "F", "_fir_uirs", FIRUIRs),
    SectionEntry("U", "R", "_restrictives", Restrictives),
]
