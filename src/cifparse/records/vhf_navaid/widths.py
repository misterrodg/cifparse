from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_512,
    field_514,
    field_516,
    field_529,
    field_531,
    field_532,
    field_533,
    field_534,
    field_535,
    field_536,
    field_537,
    field_538,
    field_539,
    field_540,
    field_561,
    field_566,
    field_571,
    field_590,
    field_591,
    field_592,
    field_593,
    field_5116,
    field_5149,
    field_5150,
    field_5152,
    field_5153,
    field_5187,
    field_5197,
    field_5205,
    field_5206,
    field_5207,
    field_5208,
    field_5209,
    field_5210,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.airport_id = FieldDefinition(6, 10, field_56)
        self.airport_region = FieldDefinition(10, 12, field_514)
        # PAD 1
        self.vhf_id = FieldDefinition(13, 17, field_533)
        # PAD 2
        self.vhf_region = FieldDefinition(19, 21, field_514)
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
        self.frequency = FieldDefinition(22, 27, field_534)
        self.nav_class = FieldDefinition(27, 32, field_535)
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.dme_id = FieldDefinition(51, 55, field_538)
        self.dme_lat = FieldDefinition(55, 64, field_536)
        self.dme_lon = FieldDefinition(64, 74, field_537)
        self.mag_var = FieldDefinition(74, 79, field_566)
        self.dme_elevation = FieldDefinition(79, 84, field_540)
        self.figure_of_merit = FieldDefinition(84, 85, field_5149)
        self.dme_bias = FieldDefinition(85, 87, field_590)
        self.frequency_protection = FieldDefinition(87, 90, field_5150)
        self.datum_code = FieldDefinition(90, 93, field_5197)
        self.vhf_name = FieldDefinition(93, 123, field_571)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.notes = FieldDefinition(23, 92, field_561)
        # RESERVED 31


class SimulationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # PAD 4
        self.fac_char = FieldDefinition(27, 32, field_593)
        # PAD 42
        self.d_mag_var = FieldDefinition(74, 79, field_539)
        self.fac_elev = FieldDefinition(79, 84, field_592)
        # RESERVED 39


class PlanningIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.fir_ident = FieldDefinition(23, 27, field_5116)
        self.uir_ident = FieldDefinition(27, 31, field_5116)
        self.se_ind = FieldDefinition(31, 32, field_5152)
        self.se_date = FieldDefinition(32, 43, field_5153)
        # RESERVED 80


class PlanningContinuationIndices(PrimaryIndices):
    def __init__(self):
        super().__init__()


class LimitationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.nlc = FieldDefinition(23, 24, field_5205)
        self.cai = FieldDefinition(24, 25, field_5206)
        self.seq_no = FieldDefinition(25, 27, field_512)
        self.sector_1 = FieldDefinition(27, 29, field_5207)
        self.dist_desc_1 = FieldDefinition(29, 30, field_5187)
        self.dist_limit_1 = FieldDefinition(30, 36, field_5208)
        self.alt_desc_1 = FieldDefinition(36, 37, field_529)
        self.alt_limit_1 = FieldDefinition(37, 43, field_5209)
        self.sector_2 = FieldDefinition(43, 45, field_5207)
        self.dist_desc_2 = FieldDefinition(45, 46, field_5187)
        self.dist_limit_2 = FieldDefinition(46, 52, field_5208)
        self.alt_desc_2 = FieldDefinition(52, 53, field_529)
        self.alt_limit_2 = FieldDefinition(53, 59, field_5209)
        self.sector_3 = FieldDefinition(59, 61, field_5207)
        self.dist_desc_3 = FieldDefinition(61, 62, field_5187)
        self.dist_limit_3 = FieldDefinition(62, 68, field_5208)
        self.alt_desc_3 = FieldDefinition(68, 69, field_529)
        self.alt_limit_3 = FieldDefinition(69, 75, field_5209)
        self.sector_4 = FieldDefinition(75, 77, field_5207)
        self.dist_desc_4 = FieldDefinition(77, 78, field_5187)
        self.dist_limit_4 = FieldDefinition(78, 84, field_5208)
        self.alt_desc_4 = FieldDefinition(84, 85, field_529)
        self.alt_limit_4 = FieldDefinition(85, 91, field_5209)
        self.sector_5 = FieldDefinition(91, 93, field_5207)
        self.dist_desc_5 = FieldDefinition(93, 94, field_5187)
        self.dist_limit_5 = FieldDefinition(94, 100, field_5208)
        self.alt_desc_5 = FieldDefinition(100, 101, field_529)
        self.alt_limit_5 = FieldDefinition(101, 107, field_5209)
        self.seq_ind = FieldDefinition(107, 108, field_5210)
        # RESERVED 15


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_sim = SimulationIndices()
w_pla = PlanningIndices()
w_plc = PlanningContinuationIndices()
w_lim = LimitationIndices()
