from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_510,
    field_514,
    field_516,
    field_531,
    field_532,
    field_533,
    field_536,
    field_537,
    field_544,
    field_545,
    field_546,
    field_547,
    field_548,
    field_549,
    field_550,
    field_551,
    field_552,
    field_561,
    field_566,
    field_567,
    field_574,
    field_580,
    field_591,
    field_593,
    field_594,
    field_595,
    field_596,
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
        self.loc_id = FieldDefinition(13, 17, field_544)
        self.cat = FieldDefinition(17, 18, field_580)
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
        self.frequency = FieldDefinition(22, 27, field_545)
        self.runway_id = FieldDefinition(27, 32, field_546)
        self.loc_lat = FieldDefinition(32, 41, field_536)
        self.loc_lon = FieldDefinition(41, 51, field_537)
        self.loc_bearing = FieldDefinition(51, 55, field_547)
        self.gs_lat = FieldDefinition(55, 64, field_536)
        self.gs_lon = FieldDefinition(64, 74, field_537)
        self.loc_dist = FieldDefinition(74, 78, field_548)
        self.plus_minus = FieldDefinition(78, 79, field_549)
        self.gs_thr_dist = FieldDefinition(79, 83, field_550)
        self.loc_width = FieldDefinition(83, 87, field_551)
        self.gs_angle = FieldDefinition(87, 90, field_552)
        self.mag_var = FieldDefinition(90, 95, field_566)
        self.tch = FieldDefinition(95, 97, field_567)
        self.gs_elevation = FieldDefinition(97, 102, field_574)
        self.support_fac = FieldDefinition(102, 106, field_533)
        self.support_region = FieldDefinition(106, 108, field_514)
        self.support_sec_code = FieldDefinition(108, 109, field_54)
        self.support_sub_code = FieldDefinition(109, 110, field_55)
        # RESERVED 13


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
        # PAD 19
        self.true_bearing = FieldDefinition(51, 55, field_594)
        self.source = FieldDefinition(55, 56, field_595)
        # PAD 31
        self.beam_width = FieldDefinition(87, 90, field_596)
        self.app_ident_1 = FieldDefinition(90, 96, field_510)
        self.app_ident_2 = FieldDefinition(96, 102, field_510)
        self.app_ident_3 = FieldDefinition(102, 108, field_510)
        self.app_ident_4 = FieldDefinition(108, 114, field_510)
        self.app_ident_5 = FieldDefinition(114, 120, field_510)
        # PAD 3


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_sim = SimulationIndices()
