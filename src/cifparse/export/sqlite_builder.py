from cifparse.functions.sql import translate_sql_types

from typing import get_args, get_origin

from sqlite3 import Cursor


def _get_base_type_name(hint) -> str:
    origin = get_origin(hint)
    if origin is not None:
        for arg in get_args(hint):
            if arg is not type(None):
                return arg.__name__
    if hasattr(hint, "__name__"):
        return hint.__name__
    return "str"


class SQLiteSchemaBuilder:
    @staticmethod
    def drop_statement(table_name: str) -> str:
        return f"DROP TABLE IF EXISTS {table_name};"

    @staticmethod
    def create_statement(table_name: str, fields: list[str], type_hints: dict) -> str:
        col_defs = []
        for f in fields:
            hint = type_hints.get(f)
            sql_type = (
                translate_sql_types(_get_base_type_name(hint)) if hint else "TEXT"
            )
            col_defs.append(f"{f} {sql_type}")
        field_string = ", ".join(col_defs)
        return f"CREATE TABLE {table_name} ({field_string});"

    @staticmethod
    def insert_template(table_name: str, fields: list[str]) -> str:
        field_string = ", ".join(fields)
        placeholders = ", ".join([f":{item}" for item in fields])
        return f"INSERT INTO {table_name} ({field_string}) VALUES ({placeholders});"

    @staticmethod
    def create_table(db_cursor: Cursor, schema) -> None:
        """Drop and create a table from any object with table_name,
        ordered_fields(), and get_fields()."""
        db_cursor.execute(SQLiteSchemaBuilder.drop_statement(schema.table_name))
        db_cursor.execute(
            SQLiteSchemaBuilder.create_statement(
                schema.table_name, schema.ordered_fields(), schema.get_fields()
            )
        )

    @staticmethod
    def process_table(db_cursor: Cursor, records: list) -> None:
        first = records[0]
        table_name = first.table_name
        fields = first.ordered_fields()
        type_hints = first.get_fields()

        db_cursor.execute(SQLiteSchemaBuilder.drop_statement(table_name))

        db_cursor.execute(
            SQLiteSchemaBuilder.create_statement(table_name, fields, type_hints)
        )

        insert = SQLiteSchemaBuilder.insert_template(table_name, fields)
        db_cursor.executemany(insert, [r.to_dict() for r in records])
