## Changelog

### [2.1.0] - 2026-11-29

- Bugfix for `parse_path_points()` returning empty `PathPoint` records and `field_5227` dropping signed orthometric heights
- Refactor Architecture: Registry-Driven Records, Export Layer, and Test Suite
  - Registry-driven architecture — Replaced hand-rolled section/record routing with a declarative \_section_registry and auto-generated getters
  - Record consolidation — Extracted shared logic into RecordBase/RestrictionBase, introduced a SubType enum, and collapsed per-type collection classes into a generic RecordCollection
  - Export layer — Separated SQL generation (SQLiteSchemaBuilder) and file export (DatabaseExporter) from record/table classes
  - Type hygiene — Named tuples for field widths, stronger type hints, explicit imports, proper logging
  - Test suite — Added pytest-based tests covering parsing, records, sections, SQL, and end-to-end CIFP processing with fixtures

### [2.0.9] - 2025-11-08

- Bugfix for missing `vert_angle` in `procedure_points` records.

### [2.0.8] - 2025-10-23

- Bugfix for incorrect lat/lon parse in `controlled_points` records.

### [2.0.7] - 2025-08-20

- Bugfix for incorrect time scale in `dist_time` field.

### [2.0.6] - 2025-08-20

- Bugfix for missing `time` field in `procedure_points`.

### [2.0.5] - 2025-06-21

- Section parsing fixes.

### [2.0.4] - 2025-06-18

- Field parsing fixes.

### [2.0.3] - 2025-06-18

- Bugfix for NDB field parsing.

### [2.0.2] - 2025-05-25

- Build bugfix.

### [2.0.1] - 2025-05-25

- Minor fixes to internal module handling.

### [2.0.0] - 2025-05-22

- Major update to parsing, record recognition, and record types. See [MIGRATION.md](./MIGRATION.md) for details.

### [1.0.1] - 2025-04-24

- Minor fixes to SQL statements.

### [1.0.0] - 2024-12-11

#### Added

- Added `validity` table to easily verify the validity period for the data in the database.

#### Changed

- Fixed the lack of foreign key references on the `controlled_airspace_segments` and `restrictive_airspace_segments` tables.
- Added detail to the `controlled_airspace_segments` and `restrictive_airspace_segments` to make querying the segment altitudes easier.

### [0.9.3] - 2024-11-25

#### Added

- Support for sqlite.

#### Changed

- All procedure parts are on the same level. This was done to handle certain procedures that are only transitions, without a core segment. In addition, it keeps all of the subsections on the same level of nesting. Access the `core` segment in the same way as you would a `runway_transition`.
- The generic `transition` has been renamed `enroute_transition` to distinguish it from other types.

#### Removed

- "Top level" `core` section of procedures. This has been relocated as a segment of type `core`, accessed in the same way as `runway_transition` and `enroute_transition`.

### [0.9.2] - 2024-07-13

- Minor fixes.

### [0.9.0] - 2024-07-13

- Initial public release.
