from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_512,
    field_514,
    field_516,
    field_519,
    field_531,
    field_532,
    field_536,
    field_537,
    field_591,
    field_5118,
    field_5119,
    field_5120,
    field_5121,
    field_5126,
    field_5128,
    field_5129,
    field_5130,
    field_5131,
    field_5132,
    field_5133,
    field_5138,
    field_5140,
    field_5152,
    field_5153,
    field_5195,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.region = FieldDefinition(6, 8, field_514)
        self.restrictive_type = FieldDefinition(8, 9, field_5128)
        self.restrictive_id = FieldDefinition(9, 19, field_5129)
        self.mult_code = FieldDefinition(19, 20, field_5130)
        self.seq_no = FieldDefinition(20, 24, field_512)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(24, 25, field_516)
        self.level = FieldDefinition(25, 26, field_519)
        self.time_zone = FieldDefinition(26, 27, field_5131)
        self.notam = FieldDefinition(27, 28, field_5132)
        # PAD 2
        self.boundary_via = FieldDefinition(30, 32, field_5118)
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.arc_lat = FieldDefinition(51, 60, field_536)
        self.arc_lon = FieldDefinition(60, 70, field_537)
        self.arc_dist = FieldDefinition(70, 74, field_5119)
        self.arc_bearing = FieldDefinition(74, 78, field_5120)
        # PAD 3
        self.lower_limit = FieldDefinition(81, 86, field_5121)
        self.lower_unit = FieldDefinition(86, 87, field_5133)
        self.upper_limit = FieldDefinition(87, 92, field_5121)
        self.upper_unit = FieldDefinition(92, 93, field_5133)
        self.restrictive_name = FieldDefinition(93, 123, field_5126)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(24, 25, field_516)
        self.application = FieldDefinition(25, 26, field_591)
        # PAD 3
        self.se_ind = FieldDefinition(29, 30, field_5152)
        self.se_date = FieldDefinition(30, 41, field_5153)
        # RESERVED 82


class TimeIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(24, 25, field_516)
        self.application = FieldDefinition(25, 26, field_591)
        self.time_zone = FieldDefinition(26, 27, field_5131)
        self.notam = FieldDefinition(27, 28, field_5132)
        self.daylight_ind = FieldDefinition(28, 29, field_5138)
        self.op_time_1 = FieldDefinition(29, 39, field_5195)
        self.op_time_2 = FieldDefinition(39, 49, field_5195)
        self.op_time_3 = FieldDefinition(49, 59, field_5195)
        self.op_time_4 = FieldDefinition(59, 69, field_5195)
        self.op_time_5 = FieldDefinition(69, 79, field_5195)
        self.op_time_6 = FieldDefinition(79, 89, field_5195)
        self.op_time_7 = FieldDefinition(89, 99, field_5195)
        self.controlling_agency = FieldDefinition(99, 123, field_5140)


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_tim = TimeIndices()
