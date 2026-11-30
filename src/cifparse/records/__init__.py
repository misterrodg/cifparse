"""ARINC 424 record definitions.

Naming convention
-----------------
Each ARINC record type follows a two-layer structure:

* ``<singular>/``  *(sub-package)* — per-sub-type definitions:
  ``primary.py``, ``continuation.py``, ``base.py``, ``widths.py``, and
  optionally ``planning.py``, ``simulation.py``, ``time.py``, etc.
  depending on what the ARINC spec defines for that section.

* ``<plural>.py``  *(module)* — the single-record assembler class
  (e.g. ``Waypoint``, ``Airport``).  It imports the sub-types from the
  package above and stitches parsed lines together into one logical
  record with ``_sub_type_attrs``.

The multi-record holder that owns *lists* of these records is
``collection.py`` (*RecordCollection*), wired up by
``_section_registry.py`` (*SectionEntry*).

Examples::

    terminal_waypoint/          airport/           runway/
      primary.py                  primary.py         primary.py
      continuation.py             continuation.py    continuation.py
      planning.py                 planning.py        simulation.py
      base.py                     base.py            base.py
      widths.py                   widths.py          widths.py

    terminal_waypoints.py       airports.py        runways.py
       └─ Waypoint                └─ Airport         └─ Runway

Cycle metadata like the data-set validity period lives outside this
package — see ``exporter._ValidityRecord``.
"""
