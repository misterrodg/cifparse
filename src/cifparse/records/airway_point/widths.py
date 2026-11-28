from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_57,
    field_58,
    field_512,
    field_513,
    field_514,
    field_516,
    field_517,
    field_518,
    field_519,
    field_523,
    field_524,
    field_525,
    field_526,
    field_527,
    field_528,
    field_530,
    field_531,
    field_532,
    field_561,
    field_591,
    field_5115,
    field_5127,
    field_5128,
    field_5129,
    field_5130,
    field_5134,
    field_5152,
    field_5153,
    field_5164,
    field_5174,
    field_5211,
    field_5254,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        # PAD 7
        self.airway_id = FieldDefinition(13, 18, field_58)
        self.six_char = FieldDefinition(18, 19, field_58)
        # PAD 6
        self.seq_no = FieldDefinition(25, 29, field_512)
        self.point_id = FieldDefinition(29, 34, field_513)
        self.point_region = FieldDefinition(34, 36, field_514)
        self.point_sec_code = FieldDefinition(36, 37, field_54)
        self.point_sub_code = FieldDefinition(37, 38, field_55)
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
        self.desc_code = FieldDefinition(39, 43, field_517)
        self.bound_code = FieldDefinition(43, 44, field_518)
        self.route_type = FieldDefinition(44, 45, field_57)
        self.level = FieldDefinition(45, 46, field_519)
        self.direct = FieldDefinition(46, 47, field_5115)
        self.cruise_id = FieldDefinition(47, 49, field_5134)
        self.eu_ind = FieldDefinition(49, 50, field_5164)
        self.rec_vhf = FieldDefinition(50, 54, field_523)
        self.rec_vhf_region = FieldDefinition(54, 56, field_514)
        self.rnp = FieldDefinition(56, 59, field_5211)
        # PAD 3
        self.theta = FieldDefinition(62, 66, field_524)
        self.rho = FieldDefinition(66, 70, field_525)
        self.out_mag_crs = FieldDefinition(70, 74, field_526)
        self.from_dist = FieldDefinition(74, 78, field_527)
        self.in_mag_crs = FieldDefinition(78, 82, field_528)
        # PAD 1
        self.min_alt_1 = FieldDefinition(83, 88, field_530)
        self.min_alt_2 = FieldDefinition(88, 93, field_530)
        self.max_alt = FieldDefinition(93, 98, field_5127)
        self.fix_radius = FieldDefinition(98, 102, field_5254)
        # RESERVED 21


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.notes = FieldDefinition(40, 109, field_561)
        # RESERVED 14


class PlanningIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.se_ind = FieldDefinition(40, 41, field_5152)
        self.se_date = FieldDefinition(41, 52, field_5153)
        # PAD 14
        self.rest_1_region = FieldDefinition(66, 68, field_514)
        self.rest_1_type = FieldDefinition(68, 69, field_5128)
        self.rest_1_designation = FieldDefinition(69, 79, field_5129)
        self.rest_1_mult_code = FieldDefinition(79, 80, field_5130)
        self.rest_2_region = FieldDefinition(80, 82, field_514)
        self.rest_2_type = FieldDefinition(82, 83, field_5128)
        self.rest_2_designation = FieldDefinition(83, 93, field_5129)
        self.rest_2_mult_code = FieldDefinition(93, 94, field_5130)
        self.rest_3_region = FieldDefinition(94, 96, field_514)
        self.rest_3_type = FieldDefinition(96, 97, field_5128)
        self.rest_3_designation = FieldDefinition(97, 107, field_5129)
        self.rest_3_mult_code = FieldDefinition(107, 108, field_5130)
        self.rest_4_region = FieldDefinition(108, 110, field_514)
        self.rest_4_type = FieldDefinition(110, 111, field_5128)
        self.rest_4_designation = FieldDefinition(111, 121, field_5129)
        self.rest_4_mult_code = FieldDefinition(121, 122, field_5130)
        self.linked_record = FieldDefinition(122, 123, field_5174)


class PlanningContinuationIndices(PrimaryIndices):
    def __init__(self):
        super().__init__()


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_pla = PlanningIndices()
w_plc = PlanningContinuationIndices()
