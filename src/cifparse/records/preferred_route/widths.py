from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_57,
    field_58,
    field_512,
    field_514,
    field_516,
    field_519,
    field_529,
    field_530,
    field_531,
    field_532,
    field_561,
    field_577,
    field_578,
    field_583,
    field_591,
    field_5115,
    field_5127,
    field_5131,
    field_5138,
    field_5194,
    field_5195,
    field_5220,
    field_5221,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        # PAD 7
        self.route_id = FieldDefinition(13, 23, field_58)
        self.use = FieldDefinition(23, 25, field_5220)
        self.seq_no = FieldDefinition(25, 29, field_512)
        # PAD 9
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.fix_id = FieldDefinition(39, 44, field_583)
        self.fix_region = FieldDefinition(44, 46, field_514)
        self.fix_sec_code = FieldDefinition(46, 47, field_54)
        self.fix_sub_code = FieldDefinition(47, 48, field_55)
        self.via = FieldDefinition(48, 51, field_577)
        self.path_id = FieldDefinition(51, 57, field_578)
        self.path_area = FieldDefinition(57, 60, field_53)
        self.level = FieldDefinition(60, 61, field_519)
        self.route_type = FieldDefinition(61, 62, field_57)
        self.int_point = FieldDefinition(62, 67, field_5194)
        self.int_region = FieldDefinition(67, 69, field_514)
        self.int_sec_code = FieldDefinition(69, 70, field_54)
        self.int_sub_code = FieldDefinition(70, 71, field_55)
        self.term_point = FieldDefinition(71, 76, field_5194)
        self.term_region = FieldDefinition(76, 78, field_514)
        self.term_sec_code = FieldDefinition(78, 79, field_54)
        self.term_sub_code = FieldDefinition(79, 80, field_55)
        self.min_alt = FieldDefinition(80, 85, field_530)
        self.max_alt = FieldDefinition(85, 90, field_5127)
        self.time_zone = FieldDefinition(90, 91, field_5131)
        self.aircraft_use = FieldDefinition(91, 93, field_5221)
        self.direction = FieldDefinition(93, 94, field_5115)
        self.alt_desc = FieldDefinition(94, 95, field_529)
        self.alt_1 = FieldDefinition(95, 100, field_530)
        self.alt_2 = FieldDefinition(100, 105, field_530)
        # RESERVED 18


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.notes = FieldDefinition(40, 109, field_561)
        # RESERVED 14


class TimeIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.time_zone = FieldDefinition(40, 41, field_5131)
        self.daylight_ind = FieldDefinition(41, 42, field_5138)
        self.op_time_1 = FieldDefinition(42, 52, field_5195)
        self.op_time_2 = FieldDefinition(52, 62, field_5195)
        self.op_time_3 = FieldDefinition(62, 72, field_5195)
        self.op_time_4 = FieldDefinition(72, 82, field_5195)
        self.op_time_5 = FieldDefinition(82, 92, field_5195)
        self.op_time_6 = FieldDefinition(92, 102, field_5195)
        self.op_time_7 = FieldDefinition(102, 112, field_5195)
        # RESERVED 11


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_tim = TimeIndices()
