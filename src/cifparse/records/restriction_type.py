from enum import Enum


class RestrictionType(str, Enum):
    ALTITUDE_EXCLUSION = "AE"  # Altitude Exclusion. The record contains altitudes, normally available, that are excluded from use for the Enroute Airway Segment. May be further restricted by “Time of Operation” information.
    CRUISING_TABLE = "TC"  # Cruising Table Replacement. The record contains only a reference to a Cruising Table Identifier. That Cruise Table will be in force, replacing the Cruise Table Identifier in the Enroute Airway segment records defined in the “Start Fix/End Fix” fields.
    SEASONAL_RESTRICTION = "SC"  # Seasonal Restriction. Record is used to close an Airway or portion of an Airway on a seasonal basis.
    NOTE_RESTRICTION = "NR"  # Note Restrictions. The record contains restrictions that do not fit the pattern of “formatted” information allowed by other “Restriction Record Types.”
