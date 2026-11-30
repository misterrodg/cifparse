"""Unit tests for field-parsing functions in cifparse.functions.record.

These functions parse fixed-width CIFP field substrings and return typed
Python values.  The test data is drawn from real FAA CIFP lines where
possible, plus hand-crafted edge cases.
"""

from cifparse.functions.record import (
    _check_empty_string,
    _get_altitude_fl,
    _get_bool,
    _get_course,
    _get_int,
    _get_lat,
    _get_lon,
    _get_magnetic_bearing_with_true,
    _get_scaled_int,
    _get_scaled_magnitude,
    _get_signed_value,
    _string_or_none,
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_512,
    field_513,
    field_514,
    field_516,
    field_521,
    field_523,
    field_524,
    field_525,
    field_526,
    field_527,
    field_528,
    field_529,
    field_530,
    field_531,
    field_532,
    field_534,
    field_536,
    field_537,
    field_539,
    field_543,
    field_546,
    field_547,
    field_551,
    field_552,
    field_554,
    field_555,
    field_557,
    field_558,
    field_559,
    field_562,
    field_564,
    field_565,
    field_566,
    field_570,
    field_571,
    field_572,
    field_573,
    field_586,
    field_591,
    field_594,
    field_595,
    field_5101,
    field_5104,
    field_5107,
    field_5108,
    field_5109,
    field_5119,
    field_5127,
    field_5204,
    field_5211,
    field_5212,
    field_5225,
    field_5226,
    field_5227,
    field_5234,
    field_5267,
    field_5268,
    field_5273,
)


# ── helpers ──────────────────────────────────────────────────────────


class TestHelpers:
    def test_check_empty_string_empty(self) -> None:
        assert _check_empty_string("") is True
        assert _check_empty_string("   ") is True

    def test_check_empty_string_nonempty(self) -> None:
        assert _check_empty_string("S") is False
        assert _check_empty_string("  S  ") is False

    def test_string_or_none_blank(self) -> None:
        assert _string_or_none("") is None
        assert _string_or_none("   ") is None

    def test_string_or_none_value(self) -> None:
        assert _string_or_none("KSEA") == "KSEA"

    def test_get_int_valid(self) -> None:
        assert _get_int("42") == 42

    def test_get_int_empty(self) -> None:
        assert _get_int("") is None

    def test_get_int_non_numeric(self) -> None:
        assert _get_int("ABC") is None

    def test_get_bool_true(self) -> None:
        assert _get_bool("Y") is True

    def test_get_bool_false(self) -> None:
        assert _get_bool("N") is False

    def test_get_bool_none(self) -> None:
        assert _get_bool("") is None
        assert _get_bool("X") is None

    def test_get_scaled_int_positive(self) -> None:
        assert _get_scaled_int(12345, -2) == 123.45

    def test_get_scaled_int_negative_scalar(self) -> None:
        assert _get_scaled_int(100, -1) == 10.0

    def test_get_scaled_magnitude_valid(self) -> None:
        assert _get_scaled_magnitude("1234", -2) == 12.34

    def test_get_scaled_magnitude_empty(self) -> None:
        assert _get_scaled_magnitude("", -1) is None

    def test_get_signed_value_positive(self) -> None:
        assert _get_signed_value("+0250", -2) == 2.5

    def test_get_signed_value_negative(self) -> None:
        assert _get_signed_value("-0050", -2) == -0.5

    def test_get_signed_value_no_sign(self) -> None:
        assert _get_signed_value("0250", -2) == 2.5

    def test_get_course_valid(self) -> None:
        assert _get_course("1800") == 180.0

    def test_get_course_empty(self) -> None:
        assert _get_course("") is None

    def test_get_altitude_fl_valid(self) -> None:
        assert _get_altitude_fl("FL180") == (True, 180)

    def test_get_altitude_fl_non_fl(self) -> None:
        assert _get_altitude_fl("05000") == (False, 5000)

    def test_get_altitude_fl_empty(self) -> None:
        assert _get_altitude_fl("") == (None, None)

    def test_get_altitude_fl_bad(self) -> None:
        assert _get_altitude_fl("UNKNN") == (None, None)


# ── record-type / area / section fields ──────────────────────────────


class TestMetaFields:
    def test_field_52_record_type(self) -> None:
        # Every CIFP data line starts with 'S'
        assert field_52("S") == "S"
        assert field_52("  ") is None

    def test_field_53_area(self) -> None:
        assert field_53("CAN") == "CAN"
        assert field_53("   ") is None

    def test_field_54_section_code(self) -> None:
        assert field_54("P") == "P"
        assert field_54("A") == "A"
        assert field_54(" ") is None

    def test_field_55_subsection_code(self) -> None:
        assert field_55("A") == "A"
        assert field_55(" ") is None


# ── identifier fields ────────────────────────────────────────────────


class TestIdentifierFields:
    def test_field_56_airport_id(self) -> None:
        assert field_56("KSEA") == "KSEA"
        assert field_56(" 00A") == "00A"
        assert field_56("") is None

    def test_field_513_fix_identifier(self) -> None:
        assert field_513("IBET") == "IBET"
        assert field_513("   ") is None

    def test_field_514_icao_region(self) -> None:
        assert field_514("K2") == "K2"
        assert field_514("PA") == "PA"
        assert field_514("  ") is None

    def test_field_523_recommended_navaid(self) -> None:
        assert field_523("MNAR") == "MNAR"
        assert field_523("") is None

    def test_field_543_waypoint_name(self) -> None:
        assert field_543("BETHEL") == "BETHEL"
        assert field_543("  ") is None

    def test_field_546_runway_id(self) -> None:
        assert field_546("RW03") == "RW03"
        assert field_546("  ") is None

    def test_field_559_runway_description(self) -> None:
        assert field_559("D") == "D"
        assert field_559(" ") is None

    def test_field_571_name(self) -> None:
        assert field_571("LOWELL FLD") == "LOWELL FLD"
        assert field_571("  ") is None

    def test_field_5107_designator(self) -> None:
        assert field_5107("ITW") == "ITW"
        assert field_5107("   ") is None

    def test_field_5273_taa_iaf(self) -> None:
        assert field_5273("SNOOK") == "SNOOK"
        assert field_5273("    ") is None


# ── integer / sequence fields ────────────────────────────────────────


class TestIntegerFields:
    def test_field_512_sequence_number(self) -> None:
        assert field_512("001") == 1
        assert field_512("   ") is None

    def test_field_516_cont_rec_no_numeric(self) -> None:
        assert field_516("0") == 0
        assert field_516("1") == 1
        assert field_516("2") == 2

    def test_field_516_cont_rec_no_alpha(self) -> None:
        """Alpha continuation record numbers map to 0-based ordinals."""
        assert field_516("A") == 0
        assert field_516("B") == 1

    def test_field_531_file_record_number(self) -> None:
        assert field_531("00001") == 1
        assert field_531("") is None

    def test_field_532_cycle_date(self) -> None:
        assert field_532("1703") == "1703"
        assert field_532("") is None

    def test_field_554_longest_runway(self) -> None:
        # from real data: "025" → 2500
        assert field_554("025") == 2500

    def test_field_555_airport_elevation(self) -> None:
        assert field_555("00252") == 252
        assert field_555("00080") == 80

    def test_field_557_runway_length(self) -> None:
        assert field_557("04517") == 4517

    def test_field_572_speed_limit(self) -> None:
        assert field_572("250") == 250

    def test_field_5109_runway_width(self) -> None:
        assert field_5109("500") == 500


# ── latitude / longitude ─────────────────────────────────────────────


class TestLatLon:
    def test_field_536_north_lat(self) -> None:
        # N59565600 → N 59° 56' 56.00"
        result = field_536("N59565600")
        assert result is not None
        assert abs(result - 59.94888888) < 0.0001

    def test_field_536_south_lat(self) -> None:
        result = field_536("S12300000")
        assert result is not None
        assert result < 0

    def test_field_537_west_lon(self) -> None:
        result = field_537("W151413200")
        assert result is not None
        assert result < 0

    def test_field_536_empty(self) -> None:
        assert field_536("         ") is None

    def test_field_537_empty(self) -> None:
        assert field_537("         ") is None

    def test_field_5267_high_precision_lat(self) -> None:
        result = field_5267("N6046183685")
        assert result is not None
        assert abs(result - 60.77176847) < 0.0001

    def test_field_5268_high_precision_lon(self) -> None:
        result = field_5268("W16150366125")
        assert result is not None
        assert result < 0


# ── magnetic / true bearing ──────────────────────────────────────────


class TestBearingFields:
    def test_field_526_magnetic(self) -> None:
        result = field_526("1800")
        assert result == (False, 180.0)

    def test_field_526_true(self) -> None:
        result = field_526("090T")
        assert result == (True, 90)

    def test_field_526_empty(self) -> None:
        assert field_526("    ") == (None, None)

    def test_field_528_inbound_magnetic(self) -> None:
        assert field_528("2700") == (False, 270.0)

    def test_field_547_localizer_bearing(self) -> None:
        # from real P-I lines
        assert field_547("0898") == (False, 89.8)

    def test_field_558_runway_bearing(self) -> None:
        assert field_558("0305") == (False, 30.5)

    def test_field_562_holding_course(self) -> None:
        assert field_562("1800") == (False, 180.0)
        assert field_562("    ") == (None, None)

    def test_field_594_true_bearing(self) -> None:
        assert field_594("4500") == 45.0
        assert field_594("") is None


# ── altitude / flight-level ──────────────────────────────────────────


class TestAltitudeFields:
    def test_field_530_fl(self) -> None:
        assert field_530("FL180") == (True, 180)

    def test_field_530_altitude(self) -> None:
        assert field_530("05000") == (False, 5000)

    def test_field_530_unknown(self) -> None:
        assert field_530("UNKNN") == (None, None)
        assert field_530("NESTB") == (None, None)

    def test_field_573_speed_limit_altitude(self) -> None:
        assert field_573("10000") == (False, 10000)
        assert field_573("FL100") == (True, 100)

    def test_field_586_cruise_altitude(self) -> None:
        assert field_586("FL350") == (True, 350)
        assert field_586("10000") == (False, 10000)

    def test_field_5127_max_altitude(self) -> None:
        assert field_5127("FL600") == (True, 600)


# ── scaled-magnitude fields ──────────────────────────────────────────


class TestScaledFields:
    def test_field_524_theta(self) -> None:
        assert field_524("1800") == 180.0
        assert field_524("") is None

    def test_field_525_rho(self) -> None:
        assert field_525("2500") == 250.0
        assert field_525("") is None

    def test_field_551_localizer_width(self) -> None:
        assert field_551("400") == 4.0

    def test_field_552_glide_slope_angle(self) -> None:
        assert field_552("300") == 3.0

    def test_field_564_leg_length(self) -> None:
        assert field_564("500") == 50.0

    def test_field_565_leg_time(self) -> None:
        assert field_565("150") == 15.0

    def test_field_5119_arc_distance(self) -> None:
        assert field_5119("100") == 10.0

    def test_field_5204_arc_radius(self) -> None:
        assert field_5204("10000") == 10.0

    def test_field_5226_glide_path_angle(self) -> None:
        assert field_5226("300") == 3.0


# ── signed-value fields ──────────────────────────────────────────────


class TestSignedFields:
    def test_field_570_vertical_angle_positive(self) -> None:
        assert field_570("+0300") == 3.0

    def test_field_570_vertical_angle_negative(self) -> None:
        assert field_570("-0300") == -3.0

    def test_field_5212_runway_gradient_positive(self) -> None:
        assert field_5212("+0050") == 0.5

    def test_field_5212_runway_gradient_negative(self) -> None:
        assert field_5212("-0050") == -0.5

    def test_field_5225_ellipsoidal_height(self) -> None:
        assert field_5225("+0050") == 5.0
        assert field_5225("-0020") == -2.0

    def test_field_5227_orthometric_height(self) -> None:
        assert field_5227("+0050") == 5.0
        assert field_5227("-0020") == -2.0


# ── boolean fields ───────────────────────────────────────────────────


class TestBooleanFields:
    def test_field_595_government_source(self) -> None:
        assert field_595("Y") is True
        assert field_595("N") is False
        assert field_595("") is None

    def test_field_5108_ifr_capability(self) -> None:
        assert field_5108("Y") is True
        assert field_5108("N") is False
        assert field_5108(" ") is None

    def test_field_5234_rnav_flag(self) -> None:
        assert field_5234("Y") is True
        assert field_5234("N") is False


# ── magnetic variation / declination ─────────────────────────────────


class TestMagVar:
    def test_field_539_mag_var_east(self) -> None:
        # E0250 → +25.0
        assert field_539("E0250") == 25.0

    def test_field_539_mag_var_west(self) -> None:
        assert field_539("W0150") == -15.0

    def test_field_539_true(self) -> None:
        assert field_539("T0000") == 0

    def test_field_566_station_declination_west(self) -> None:
        assert field_566("W1500") == -150.0

    def test_field_566_station_declination_grid(self) -> None:
        assert field_566("G0000") == 0


# ── distance/time with type discriminator ────────────────────────────


class TestDistanceTime:
    def test_field_527_time(self) -> None:
        result = field_527("T150")
        assert result == (True, 15.0)

    def test_field_527_distance(self) -> None:
        result = field_527("2500")
        assert result == (False, 250.0)

    def test_field_527_empty(self) -> None:
        assert field_527("    ") == (None, None)


# ── frequency fields ─────────────────────────────────────────────────


class TestFrequency:
    def test_field_534_vor_frequency(self) -> None:
        # VOR freq: 11350 → 113.50
        assert field_534("11350", "VOR") == 113.50

    def test_field_534_ndb_frequency(self) -> None:
        assert field_534("350", "NDB") == 35.0

    def test_field_534_empty(self) -> None:
        assert field_534("", "VOR") is None


# ── special parsers ──────────────────────────────────────────────────


class TestSpecialParsers:
    def test_field_521_path_termination(self) -> None:
        assert field_521("IF") == "IF"
        assert field_521(" ") is None

    def test_field_529_altitude_description(self) -> None:
        assert field_529("+") == "+"
        assert field_529(" ") is None

    def test_field_591_cont_rec_app_type_standard(self) -> None:
        assert field_591("A") == "A"

    def test_field_5101_comm_type(self) -> None:
        assert field_5101("V") == "V"

    def test_field_5104_freq_unit(self) -> None:
        assert field_5104("H") == "H"
        assert field_5104("V") == "V"

    def test_field_5211_rnp(self) -> None:
        # Standard RNP: "100" → 10.0
        assert field_5211("100") == 10.0

    def test_field_5211_rnp_exponent_form(self) -> None:
        # "013" means 1 × 10^-3 = 0.001
        assert field_5211("013") == 0.001
