from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_57,
    field_59,
    field_510,
    field_511,
    field_512,
    field_513,
    field_514,
    field_516,
    field_517,
    field_520,
    field_521,
    field_522,
    field_523,
    field_524,
    field_525,
    field_526,
    field_527,
    field_529,
    field_530,
    field_531,
    field_532,
    field_553,
    field_567,
    field_570,
    field_572,
    field_581,
    field_591,
    field_5130,
    field_5144,
    field_5152,
    field_5153,
    field_5170,
    field_5171,
    field_5204,
    field_5211,
    field_5222,
    field_5260,
    field_5261,
    field_5271,
    field_5272,
    field_5275,
    field_5276,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.fac_id = FieldDefinition(6, 10, field_56)
        self.fac_region = FieldDefinition(10, 12, field_514)
        self.fac_sub_code = FieldDefinition(12, 13, field_55)
        self.procedure_id = FieldDefinition(13, 19, field_59)
        # Above technically also field_510, but processing is same
        self.procedure_type = FieldDefinition(19, 20, field_57)
        self.transition_id = FieldDefinition(20, 25, field_511)
        # PAD 1
        self.seq_no = FieldDefinition(26, 29, field_512)
        self.fix_id = FieldDefinition(29, 34, field_513)
        self.fix_region = FieldDefinition(34, 36, field_514)
        self.fix_sec_code = FieldDefinition(36, 37, field_54)
        self.fix_sub_code = FieldDefinition(37, 38, field_55)
        #
        # OTHER
        # FIELDS
        #
        # PAD 3
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.desc_code = FieldDefinition(39, 43, field_517)
        self.turn_direction = FieldDefinition(43, 44, field_520)
        self.rnp = FieldDefinition(44, 47, field_5211)
        self.path_term = FieldDefinition(47, 49, field_521)
        self.tdv = FieldDefinition(49, 50, field_522)
        self.rec_vhf = FieldDefinition(50, 54, field_523)
        self.rec_vhf_region = FieldDefinition(54, 56, field_514)
        self.arc_radius = FieldDefinition(56, 62, field_5204)
        self.theta = FieldDefinition(62, 66, field_524)
        self.rho = FieldDefinition(66, 70, field_525)
        self.course = FieldDefinition(70, 74, field_526)
        self.dist_time = FieldDefinition(74, 78, field_527)
        self.rec_vhf_sec_code = FieldDefinition(78, 79, field_54)
        self.rec_vhf_sub_code = FieldDefinition(79, 80, field_55)
        # RESERVED 2
        self.alt_desc = FieldDefinition(82, 83, field_529)
        self.atc = FieldDefinition(83, 84, field_581)
        self.alt_1 = FieldDefinition(84, 89, field_530)
        self.alt_2 = FieldDefinition(89, 94, field_530)
        self.trans_alt = FieldDefinition(94, 99, field_553)
        self.speed_limit = FieldDefinition(99, 102, field_572)
        self.vert_angle = FieldDefinition(102, 106, field_570)
        self.center_fix = FieldDefinition(106, 111, field_5144)
        # Above technically also field_5271, but processing is same
        self.mult_code = FieldDefinition(111, 112, field_5130)
        # Above technically also field_5272, but processing is same
        self.center_fix_region = FieldDefinition(112, 114, field_514)
        self.center_fix_sec_code = FieldDefinition(114, 115, field_54)
        self.center_fix_sub_code = FieldDefinition(115, 116, field_55)
        self.gns_fms_id = FieldDefinition(116, 117, field_5222)
        self.speed_desc = FieldDefinition(117, 118, field_5261)
        self.rte_qual_1 = FieldDefinition(118, 119, field_57)
        self.rte_qual_2 = FieldDefinition(119, 120, field_57)
        # PAD 3


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.dh_cat_a = FieldDefinition(40, 44, field_5170)
        self.dh_cat_b = FieldDefinition(44, 48, field_5170)
        self.dh_cat_c = FieldDefinition(48, 52, field_5170)
        self.dh_cat_d = FieldDefinition(52, 56, field_5170)
        self.mda_cat_a = FieldDefinition(56, 60, field_5171)
        self.mda_cat_b = FieldDefinition(60, 64, field_5171)
        self.mda_cat_c = FieldDefinition(64, 68, field_5171)
        self.mda_cat_d = FieldDefinition(68, 72, field_5171)
        self.tch = FieldDefinition(72, 75, field_567)
        self.alt_desc = FieldDefinition(75, 76, field_529)
        self.loc_alt = FieldDefinition(76, 81, field_530)
        self.vert_angle = FieldDefinition(81, 85, field_570)
        # PAD 4
        self.rnp = FieldDefinition(89, 92, field_5211)
        # RESERVED 26
        self.rte_qual_1 = FieldDefinition(118, 119, field_57)
        self.rte_qual_2 = FieldDefinition(119, 120, field_57)
        # PAD 3


class SimulationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.fas_block = FieldDefinition(40, 41, field_5276)
        self.fas_service = FieldDefinition(41, 51, field_5275)
        self.l_vnav_block = FieldDefinition(51, 52, field_5276)
        self.l_vnav_service = FieldDefinition(52, 62, field_5275)
        self.lnav_block = FieldDefinition(62, 63, field_5276)
        self.lnav_service = FieldDefinition(63, 73, field_5275)
        # RESERVED 45
        self.app_rte_type_1 = FieldDefinition(118, 119, field_57)
        self.app_rte_type_2 = FieldDefinition(119, 120, field_57)
        # PAD 3


class PlanningIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.se_ind = FieldDefinition(40, 41, field_5152)
        self.se_date = FieldDefinition(41, 52, field_5153)
        # PAD 22
        self.leg_dist = FieldDefinition(74, 78, field_5260)
        # RESERVED 45


class PlanningContinuationIndices(PrimaryIndices):
    def __init__(self):
        super().__init__()


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_pla = PlanningIndices()
w_plc = PlanningContinuationIndices()
w_sim = SimulationIndices()
