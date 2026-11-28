from .records._section_registry import _SECTIONS
from .records.validity import Validity

from .sections import Sections

from .records.moras import MORA, MORAs
from .records.vhf_navaids import VHFNavaid, VHFNavaids
from .records.ndb_navaids import NDBNavaid, NDBNavaids
from .records.waypoints import Waypoint, Waypoints
from .records.airway_markers import AirwayMarker, AirwayMarkers
from .records.holds import Hold, Holds
from .records.airway_points import AirwayPoint, AirwayPoints
from .records.preferred_routes import PreferredRoute, PreferredRoutes
from .records.airway_restrictions import AirwayRestriction, AirwayRestrictions
from .records.enroute_comms import EnrouteComm, EnrouteComms
from .records.heliports import Heliport, Heliports
from .records.heli_waypoints import HeliWaypoint, HeliWaypoints
from .records.heli_procedures import HeliProcedure, HeliProcedures
from .records.heli_taas import HeliTAA, HeliTAAs
from .records.heli_msas import HeliMSA, HeliMSAs
from .records.heli_terminal_comms import HeliTerminalComm, HeliTerminalComms
from .records.airports import Airport, Airports
from .records.airport_gates import Gate, Gates
from .records.procedures import ProcedurePoint, ProcedurePoints
from .records.runways import Runway, Runways
from .records.loc_gss import LOC_GS, LOC_GSs
from .records.company_routes import CompanyRoute, CompanyRoutes
from .records.alternate_records import AlternateRecord, AlternateRecords
from .records.taas import TAA, TAAs
from .records.mlss import MLS, MLSs
from .records.terminal_markers import TerminalMarker, TerminalMarkers
from .records.path_points import PathPoint, PathPoints
from .records.flight_plannings import FlightPlanning, FlightPlannings
from .records.msas import MSA, MSAs
from .records.glss import GLS, GLSs
from .records.terminal_comms import TerminalComm, TerminalComms
from .records.cruise_tables import CruiseTable, CruiseTables
from .records.reference_tables import ReferenceTable, ReferenceTables
from .records.controlleds import Controlled, Controlleds
from .records.fir_uirs import FIRUIR, FIRUIRs
from .records.restrictives import Restrictive, Restrictives


import logging
import os
import re

from datetime import datetime, timedelta
from sqlite3 import connect

logger = logging.getLogger(__name__)

CYCLE_LENGTH_DAYS = 28


class CIFP:
    _exists: bool
    _file_path: str
    _cycle_id: str | None
    _effective_from: str | None
    _effective_to: str | None

    _sections: Sections

    _moras: MORAs
    _vhf_navaids: VHFNavaids
    _ndb_navaids: NDBNavaids
    _enroute_waypoints: Waypoints
    _airway_markers: AirwayMarkers
    _holds: Holds
    _airway_points: AirwayPoints
    _preferred_routes: PreferredRoutes
    _airway_restrictions: AirwayRestrictions
    _enroute_comms: EnrouteComms
    _heliports: Heliports
    _heli_terminal_waypoints: HeliWaypoints
    _heli_procedures: HeliProcedures
    _heli_taas: HeliTAAs
    _heli_msas: HeliMSAs
    _heli_terminal_comms: HeliTerminalComms
    _airports: Airports
    _gates: Gates
    _terminal_waypoints: Waypoints
    _procedures: ProcedurePoints
    _runways: Runways
    _loc_gss: LOC_GSs
    _company_routes: CompanyRoutes
    _alternate_records: AlternateRecords
    _taas: TAAs
    _mlss: MLSs
    _terminal_markers: TerminalMarkers
    _path_points: PathPoints
    _flight_plannings: FlightPlannings
    _msas: MSAs
    _glss: GLSs
    _terminal_comms: TerminalComms
    _cruise_tables: CruiseTables
    _reference_tables: ReferenceTables
    _controlleds: Controlleds
    _fir_uirs: FIRUIRs
    _restrictives: Restrictives

    def __init__(self, path: str) -> None:
        self._exists = False
        self._file_path = ""
        self._cycle_id = None
        self._effective_from = None
        self._effective_to = None

        self._set_path(path)

        if self._exists:
            with open(self._file_path) as cifp_file:
                self._sections = Sections(list(cifp_file))

    def _set_path(self, path: str) -> None:
        self._file_path = path
        if os.path.exists(self._file_path):
            logger.info(f"CIFP Parser :: Found CIFP file at: {path}")
            self._exists = True
        else:
            logger.info(
                f"CIFP Parser :: Unable to find CIFP file at: {path} :: Interpreted as {path}"
            )

    def _verify_date_format(self, text: str) -> bool:
        pattern = r"^(0[1-9]|[12]\d|3[01]) (JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC) \d{4}$"
        return bool(re.match(pattern, text))

    def _set_header(self) -> None:
        line = self._sections.get_header()
        self._cycle_id = line[80:84]
        effective_from_str = line[96:107]
        if self._verify_date_format(effective_from_str):
            effective_from_obj = datetime.strptime(effective_from_str, "%d %b %Y")
            self._effective_from = effective_from_obj.strftime("%Y-%m-%d")
            effective_to_obj = effective_from_obj + timedelta(days=CYCLE_LENGTH_DAYS)
            self._effective_to = effective_to_obj.strftime("%Y-%m-%d")

    def parse(self) -> None:
        if not self._exists:
            return
        for entry in _SECTIONS:
            lines = self._sections.get_lines(entry.attr_name)
            if lines:
                setattr(
                    self, entry.attr_name, entry.aggregate(lines, **entry.extra_kwargs)
                )

    def to_db(self, db_file_path: str) -> None:
        if os.path.exists(db_file_path):
            os.remove(db_file_path)

        connection = connect(db_file_path)
        db_cursor = connection.cursor()

        self._set_header()
        if self._cycle_id and self._effective_from and self._effective_to:
            validity = Validity(
                self._cycle_id, self._effective_from, self._effective_to
            )
            validity.to_db(db_cursor)

        for entry in _SECTIONS:
            obj = getattr(self, entry.attr_name, None)
            if obj:
                obj.to_db(db_cursor)

        connection.commit()
        connection.close()

    def get_moras(self) -> list[MORA]:
        return self._moras.records

    def get_vhf_navaids(self) -> list[VHFNavaid]:
        return self._vhf_navaids.records

    def get_ndb_navaids(self) -> list[NDBNavaid]:
        return self._ndb_navaids.records

    def get_enroute_waypoints(self) -> list[Waypoint]:
        return self._enroute_waypoints.records

    def get_airway_markers(self) -> list[AirwayMarker]:
        return self._airway_markers.records

    def get_holds(self) -> list[Hold]:
        return self._holds.records

    def get_airway_points(self) -> list[AirwayPoint]:
        return self._airway_points.records

    def get_preferred_routes(self) -> list[PreferredRoute]:
        return self._preferred_routes.records

    def get_airway_restrictions(self) -> list[AirwayRestriction]:
        return self._airway_restrictions.records

    def get_enroute_comms(self) -> list[EnrouteComm]:
        return self._enroute_comms.records

    def get_heliports(self) -> list[Heliport]:
        return self._heliports.records

    def get_heli_terminal_waypoints(self) -> list[HeliWaypoint]:
        return self._heli_terminal_waypoints.records

    def get_heli_procedures(self) -> list[HeliProcedure]:
        return self._heli_procedures.records

    def get_heli_taas(self) -> list[HeliTAA]:
        return self._heli_taas.records

    def get_heli_msas(self) -> list[HeliMSA]:
        return self._heli_msas.records

    def get_heli_terminal_comms(self) -> list[HeliTerminalComm]:
        return self._heli_terminal_comms.records

    def get_airports(self) -> list[Airport]:
        return self._airports.records

    def get_gates(self) -> list[Gate]:
        return self._gates.records

    def get_terminal_waypoints(self) -> list[Waypoint]:
        return self._terminal_waypoints.records

    def get_procedures(self) -> list[ProcedurePoint]:
        return self._procedures.records

    def get_runways(self) -> list[Runway]:
        return self._runways.records

    def get_loc_gss(self) -> list[LOC_GS]:
        return self._loc_gss.records

    def get_company_routes(self) -> list[CompanyRoute]:
        return self._company_routes.records

    def get_alternate_records(self) -> list[AlternateRecord]:
        return self._alternate_records.records

    def get_taas(self) -> list[TAA]:
        return self._taas.records

    def get_mlss(self) -> list[MLS]:
        return self._mlss.records

    def get_terminal_markers(self) -> list[TerminalMarker]:
        return self._terminal_markers.records

    def get_path_points(self) -> list[PathPoint]:
        return self._path_points.records

    def get_flight_plannings(self) -> list[FlightPlanning]:
        return self._flight_plannings.records

    def get_msas(self) -> list[MSA]:
        return self._msas.records

    def get_glss(self) -> list[GLS]:
        return self._glss.records

    def get_terminal_comms(self) -> list[TerminalComm]:
        return self._terminal_comms.records

    def get_fir_uir(self) -> list[FIRUIR]:
        return self._fir_uirs.records

    def get_cruise_tables(self) -> list[CruiseTable]:
        return self._cruise_tables.records

    def get_reference_tables(self) -> list[ReferenceTable]:
        return self._reference_tables.records

    def get_controlled(self) -> list[Controlled]:
        return self._controlleds.records

    def get_restrictive(self) -> list[Restrictive]:
        return self._restrictives.records
