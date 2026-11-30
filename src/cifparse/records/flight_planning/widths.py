from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_57,
    field_59,
    field_511,
    field_512,
    field_513,
    field_514,
    field_516,
    field_526,
    field_529,
    field_531,
    field_532,
    field_572,
    field_591,
    field_5131,
    field_5134,
    field_5138,
    field_5195,
    field_5231,
    field_5232,
    field_5233,
    field_5234,
    field_5235,
    field_5236,
    field_5237,
    field_5238,
    field_5239,
    field_5240,
    field_5241,
    field_5261,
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
        self.procedure_id = FieldDefinition(13, 19, field_59)
        self.procedure_type = FieldDefinition(19, 20, field_57)
        self.runway_transition_id = FieldDefinition(20, 25, field_511)
        self.runway_transition_point = FieldDefinition(25, 30, field_513)
        self.runway_transition_region = FieldDefinition(30, 32, field_514)
        self.runway_transition_sec_code = FieldDefinition(32, 33, field_54)
        self.runway_transition_sub_code = FieldDefinition(33, 34, field_55)
        self.runway_transition_atd = FieldDefinition(34, 37, field_5231)
        self.common_point = FieldDefinition(37, 42, field_513)
        self.common_point_region = FieldDefinition(42, 44, field_514)
        self.common_point_sec_code = FieldDefinition(44, 45, field_54)
        self.common_point_sub_code = FieldDefinition(45, 46, field_55)
        self.common_point_atd = FieldDefinition(46, 49, field_5231)
        self.enroute_transition_id = FieldDefinition(49, 54, field_511)
        self.enroute_transition_point = FieldDefinition(54, 59, field_513)
        self.enroute_transition_region = FieldDefinition(59, 61, field_514)
        self.enroute_transition_sec_code = FieldDefinition(61, 62, field_54)
        self.enroute_transition_sub_code = FieldDefinition(62, 63, field_55)
        self.enroute_transition_atd = FieldDefinition(63, 66, field_5231)
        self.seq_no = FieldDefinition(66, 69, field_512)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(69, 70, field_516)
        self.noe = FieldDefinition(70, 74, field_5232)
        self.turbo = FieldDefinition(74, 75, field_5233)
        self.rnav = FieldDefinition(75, 76, field_5234)
        self.atc_wc = FieldDefinition(76, 77, field_5235)
        self.atc_id = FieldDefinition(77, 84, field_5236)
        self.time_zone = FieldDefinition(84, 85, field_5131)
        self.description = FieldDefinition(85, 100, field_5237)
        self.ltc = FieldDefinition(100, 102, field_5238)
        self.rpt = FieldDefinition(102, 103, field_5239)
        self.out_mag_crs = FieldDefinition(103, 107, field_526)
        self.alt_desc = FieldDefinition(107, 108, field_529)
        self.alt_1 = FieldDefinition(108, 111, field_5240)
        self.alt_2 = FieldDefinition(111, 114, field_5240)
        self.speed_limit = FieldDefinition(114, 117, field_572)
        self.cruise_id = FieldDefinition(117, 119, field_5134)
        self.speed_desc = FieldDefinition(119, 120, field_5261)
        # PAD 3


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(69, 70, field_516)
        self.application = FieldDefinition(70, 71, field_591)
        self.intermediate_id_1 = FieldDefinition(71, 76, field_513)
        self.intermediate_region_1 = FieldDefinition(76, 78, field_514)
        self.intermediate_sec_code_1 = FieldDefinition(78, 79, field_54)
        self.intermediate_sub_code_1 = FieldDefinition(79, 80, field_55)
        self.intermediate_atd_1 = FieldDefinition(80, 83, field_5231)
        self.frt_code_1 = FieldDefinition(83, 84, field_5241)
        self.intermediate_id_2 = FieldDefinition(84, 89, field_513)
        self.intermediate_region_2 = FieldDefinition(89, 91, field_514)
        self.intermediate_sec_code_2 = FieldDefinition(91, 92, field_54)
        self.intermediate_sub_code_2 = FieldDefinition(92, 93, field_55)
        self.intermediate_atd_2 = FieldDefinition(93, 96, field_5231)
        self.frt_code_2 = FieldDefinition(96, 97, field_5241)
        self.intermediate_id_3 = FieldDefinition(97, 102, field_513)
        self.intermediate_region_3 = FieldDefinition(102, 104, field_514)
        self.intermediate_sec_code_3 = FieldDefinition(104, 105, field_54)
        self.intermediate_sub_code_3 = FieldDefinition(105, 106, field_55)
        self.intermediate_atd_3 = FieldDefinition(106, 109, field_5231)
        self.frt_code_3 = FieldDefinition(109, 110, field_5241)
        self.intermediate_id_4 = FieldDefinition(110, 115, field_513)
        self.intermediate_region_4 = FieldDefinition(115, 117, field_514)
        self.intermediate_sec_code_4 = FieldDefinition(117, 118, field_54)
        self.intermediate_sub_code_4 = FieldDefinition(118, 119, field_55)
        self.intermediate_atd_4 = FieldDefinition(119, 122, field_5231)
        self.frt_code_4 = FieldDefinition(122, 123, field_5241)


class TimeIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(69, 70, field_516)
        self.application = FieldDefinition(70, 71, field_591)
        self.time_zone = FieldDefinition(71, 72, field_5131)
        self.daylight_ind = FieldDefinition(72, 73, field_5138)
        self.op_time_1 = FieldDefinition(73, 83, field_5195)
        self.op_time_2 = FieldDefinition(83, 93, field_5195)
        self.op_time_3 = FieldDefinition(93, 103, field_5195)
        self.op_time_4 = FieldDefinition(103, 113, field_5195)
        self.op_time_5 = FieldDefinition(113, 123, field_5195)


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_tim = TimeIndices()
