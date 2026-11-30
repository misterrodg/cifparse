from __future__ import annotations

from typing import TYPE_CHECKING

from cifparse.export.sqlite_builder import SQLiteSchemaBuilder as sql_builder

from .table_base import TableBase
from .airway_point.base import Base as AirwayPointBase
from .controlled.primary import Primary as ControlledPrimary
from .heli_procedure.base import Base as HeliProcedureBase
from .procedure.base import Base as ProcedureBase
from .restrictive.primary import Primary as RestrictivePrimary

if TYPE_CHECKING:
    from sqlite3 import Cursor


class _AirwaysDerived(AirwayPointBase):
    def __init__(self) -> None:
        super().__init__("airways")

    def ordered_fields(self) -> list[str]:
        return ["st", "area", "sec_code", "sub_code", "airway_id", "six_char"]


def _create_airways_table(db_cursor: Cursor) -> None:
    sql_builder.create_table(db_cursor, _AirwaysDerived())
    db_cursor.execute(
        "INSERT INTO airways SELECT DISTINCT "
        "st, area, sec_code, sub_code, airway_id, six_char "
        "FROM airway_points;"
    )


class _ProceduresDerived(ProcedureBase):
    def __init__(self) -> None:
        super().__init__("procedures")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "fac_id",
            "fac_region",
            "fac_sub_code",
            "procedure_id",
        ]


class _ProcedureSegmentsDerived(ProcedureBase):
    def __init__(self) -> None:
        super().__init__("procedure_segments")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "fac_id",
            "fac_region",
            "fac_sub_code",
            "procedure_id",
            "procedure_type",
            "transition_id",
        ]


def _create_procedures_tables(db_cursor: Cursor) -> None:
    for schema in (_ProceduresDerived(), _ProcedureSegmentsDerived()):
        sql_builder.create_table(db_cursor, schema)

    db_cursor.execute(
        "INSERT INTO procedures SELECT DISTINCT "
        "st, area, sec_code, fac_id, fac_region, fac_sub_code, procedure_id "
        "FROM procedure_points;"
    )
    db_cursor.execute(
        "INSERT INTO procedure_segments SELECT DISTINCT "
        "st, area, sec_code, fac_id, fac_region, fac_sub_code, "
        "procedure_id, procedure_type, transition_id "
        "FROM procedure_points;"
    )


class _HeliProceduresDerived(HeliProcedureBase):
    def __init__(self) -> None:
        super().__init__("heli_procedures")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "fac_id",
            "fac_region",
            "fac_sub_code",
            "procedure_id",
        ]


class _HeliProcedureSegmentsDerived(HeliProcedureBase):
    def __init__(self) -> None:
        super().__init__("heli_procedure_segments")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "fac_id",
            "fac_region",
            "fac_sub_code",
            "procedure_id",
            "procedure_type",
            "transition_id",
        ]


def _create_heli_procedures_tables(db_cursor: Cursor) -> None:
    for schema in (_HeliProceduresDerived(), _HeliProcedureSegmentsDerived()):
        sql_builder.create_table(db_cursor, schema)

    db_cursor.execute(
        "INSERT INTO heli_procedures SELECT DISTINCT "
        "st, area, sec_code, fac_id, fac_region, fac_sub_code, procedure_id "
        "FROM heli_procedure_points;"
    )
    db_cursor.execute(
        "INSERT INTO heli_procedure_segments SELECT DISTINCT "
        "st, area, sec_code, fac_id, fac_region, fac_sub_code, "
        "procedure_id, procedure_type, transition_id "
        "FROM heli_procedure_points;"
    )


class _ControlledsDerived(ControlledPrimary):
    def __init__(self) -> None:
        TableBase.__init__(self, "controlleds")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "sub_code",
            "center_region",
            "airspace_type",
            "center_id",
            "center_sec_code",
            "center_sub_code",
            "airspace_class",
            "airspace_name",
        ]


class _ControlledAirspaceSegmentsDerived(ControlledPrimary):
    def __init__(self) -> None:
        TableBase.__init__(self, "controlled_airspace_segments")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "sub_code",
            "center_region",
            "airspace_type",
            "center_id",
            "center_sec_code",
            "center_sub_code",
            "airspace_class",
            "mult_code",
            "lower_limit",
            "lower_unit",
            "upper_limit",
            "upper_unit",
            "airspace_name",
        ]


def _create_controlleds_tables(db_cursor: Cursor) -> None:
    for schema in (_ControlledsDerived(), _ControlledAirspaceSegmentsDerived()):
        sql_builder.create_table(db_cursor, schema)

    db_cursor.execute(
        "INSERT INTO controlleds SELECT DISTINCT "
        "st, area, sec_code, sub_code, center_region, airspace_type, "
        "center_id, center_sec_code, center_sub_code, "
        "airspace_class, airspace_name "
        "FROM controlled_points "
        "WHERE airspace_name IS NOT NULL;"
    )
    db_cursor.execute(
        "INSERT INTO controlled_airspace_segments SELECT "
        "st, area, sec_code, sub_code, center_region, airspace_type, "
        "center_id, center_sec_code, center_sub_code, airspace_class, "
        "mult_code, lower_limit, lower_unit, upper_limit, upper_unit, airspace_name "
        "FROM controlled_points "
        "WHERE lower_limit IS NOT NULL OR upper_limit IS NOT NULL;"
    )


class _RestrictivesDerived(RestrictivePrimary):
    def __init__(self) -> None:
        TableBase.__init__(self, "restrictives")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "sub_code",
            "region",
            "restrictive_type",
            "restrictive_id",
            "restrictive_name",
        ]


class _RestrictiveSegmentsDerived(RestrictivePrimary):
    def __init__(self) -> None:
        TableBase.__init__(self, "restrictive_segments")

    def ordered_fields(self) -> list[str]:
        return [
            "st",
            "area",
            "sec_code",
            "sub_code",
            "restrictive_id",
            "mult_code",
            "lower_limit",
            "lower_unit",
            "upper_limit",
            "upper_unit",
            "restrictive_name",
        ]


def _create_restrictives_tables(db_cursor: Cursor) -> None:
    for schema in (_RestrictivesDerived(), _RestrictiveSegmentsDerived()):
        sql_builder.create_table(db_cursor, schema)

    db_cursor.execute(
        "INSERT INTO restrictives SELECT DISTINCT "
        "st, area, sec_code, sub_code, region, restrictive_type, "
        "restrictive_id, restrictive_name "
        "FROM restrictive_points "
        "WHERE restrictive_name IS NOT NULL;"
    )
    db_cursor.execute(
        "INSERT INTO restrictive_segments SELECT "
        "st, area, sec_code, sub_code, restrictive_id, "
        "mult_code, lower_limit, lower_unit, upper_limit, upper_unit, restrictive_name "
        "FROM restrictive_points "
        "WHERE lower_limit IS NOT NULL OR upper_limit IS NOT NULL;"
    )
