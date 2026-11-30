from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_514,
    field_516,
    field_523,
    field_531,
    field_532,
    field_536,
    field_537,
    field_539,
    field_553,
    field_554,
    field_555,
    field_561,
    field_571,
    field_572,
    field_573,
    field_591,
    field_5107,
    field_5108,
    field_5116,
    field_5152,
    field_5153,
    field_5165,
    field_5177,
    field_5178,
    field_5179,
    field_5197,
    field_5217,
    field_5249,
)


class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.airport_id = FieldDefinition(6, 10, field_56)
        self.airport_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.iata = FieldDefinition(13, 16, field_5107)
        # RESERVED 2
        # PAD 3
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.limit_alt = FieldDefinition(22, 27, field_573)
        self.longest = FieldDefinition(27, 30, field_554)
        self.is_ifr = FieldDefinition(30, 31, field_5108)
        self.longest_surface = FieldDefinition(31, 32, field_5249)
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.mag_var = FieldDefinition(51, 56, field_539)
        self.elevation = FieldDefinition(56, 61, field_555)
        self.speed_limit = FieldDefinition(61, 64, field_572)
        self.rec_vhf = FieldDefinition(64, 68, field_523)
        self.rec_vhf_region = FieldDefinition(68, 70, field_514)
        self.transition_alt = FieldDefinition(70, 75, field_553)
        self.transition_level = FieldDefinition(75, 80, field_553)
        self.usage = FieldDefinition(80, 81, field_5177)
        self.time_zone = FieldDefinition(81, 84, field_5178)
        self.daylight_ind = FieldDefinition(84, 85, field_5179)
        self.mag_true = FieldDefinition(85, 86, field_5165)
        self.datum_code = FieldDefinition(86, 89, field_5197)
        # RESERVED 4
        self.airport_name = FieldDefinition(93, 123, field_571)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.notes = FieldDefinition(23, 93, field_561)
        # RESERVED 30


class PlanningIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.fir_ident = FieldDefinition(23, 27, field_5116)
        self.uir_ident = FieldDefinition(27, 31, field_5116)
        self.se_ind = FieldDefinition(31, 32, field_5152)
        self.se_date = FieldDefinition(32, 43, field_5153)
        # RESERVED 23
        self.as_ind = FieldDefinition(66, 67, field_5217)
        self.as_airport_id = FieldDefinition(67, 71, field_56)
        self.as_code = FieldDefinition(71, 73, field_514)
        # RESERVED 50


class PlanningContinuationIndices(PrimaryIndices):
    def __init__(self):
        super().__init__()


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_pla = PlanningIndices()
w_plc = PlanningContinuationIndices()
