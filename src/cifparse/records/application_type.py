from enum import Enum


class ApplicationType(str, Enum):
    STANDARD = "A"  # A standard Continuation containing notes or other formatted data
    COMBINED = (
        "B"  # Combined Controlling Agency/Call Sign and formatted Time of Operation
    )
    CALLSIGN = "C"  # Call Sign/Controlling Agency Continuation
    EXTENSION = "E"  # Primary Record Extension
    LIMITATION = "L"  # VHF Navaid Limitation Continuation
    NARRATIVE = "N"  # A Sector Narrative Continuation
    TIME = "T"  # A Time of Operations Continuation, “formatted time data”
    NAR_TIME = "U"  # A Time of Operations Continuation “Narrative time data”
    SE_TIME = "V"  # A Time of Operations Continuation, Start/End Date
    PLANNING = "P"  # A Flight Planning Application Continuation
    PLANNING_CONTINUATION = (
        "Q"  # A Flight Planning Application Primary Data Continuation
    )
    SIMULATION = "S"  # Simulation Application Continuation
    PROCEDURE = "W"  # An Airport or Heliport Procedure Data Continuation with SBAS use authorization information
