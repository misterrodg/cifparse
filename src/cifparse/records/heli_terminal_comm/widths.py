from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_514,
    field_516,
    field_529,
    field_531,
    field_532,
    field_536,
    field_537,
    field_539,
    field_541,
    field_591,
    field_592,
    field_5101,
    field_5102,
    field_5103,
    field_5104,
    field_5105,
    field_5106,
    field_5131,
    field_5132,
    field_5138,
    field_5181,
    field_5182,
    field_5183,
    field_5184,
    field_5185,
    field_5186,
    field_5187,
    field_5188,
    field_5195,
    field_5198,
    field_5199,
    field_5200,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.heliport_id = FieldDefinition(6, 10, field_541)
        self.heliport_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.comm_type = FieldDefinition(13, 16, field_5101)
        self.comm_freq = FieldDefinition(16, 23, field_5103)
        self.gt = FieldDefinition(23, 24, field_5182)
        self.freq_unit = FieldDefinition(24, 25, field_5104)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(25, 26, field_516)
        self.serv_ind = FieldDefinition(26, 29, field_5106)
        self.radar = FieldDefinition(29, 30, field_5102)
        self.modulation = FieldDefinition(30, 31, field_5198)
        self.sig_em = FieldDefinition(31, 32, field_5199)
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.mag_var = FieldDefinition(51, 56, field_539)
        self.fac_elev = FieldDefinition(56, 61, field_592)
        self.h24_ind = FieldDefinition(61, 62, field_5181)
        self.sector = FieldDefinition(62, 68, field_5183)
        self.alt_desc = FieldDefinition(68, 69, field_529)
        self.alt_1 = FieldDefinition(69, 74, field_5184)
        self.alt_2 = FieldDefinition(74, 79, field_5184)
        self.sector_fac = FieldDefinition(79, 83, field_5185)
        self.sector_region = FieldDefinition(83, 85, field_514)
        self.sector_sec_code = FieldDefinition(85, 86, field_54)
        self.sector_sub_code = FieldDefinition(86, 87, field_55)
        self.dist_desc = FieldDefinition(87, 88, field_5187)
        self.comm_dist = FieldDefinition(88, 90, field_5188)
        self.remote_fac = FieldDefinition(90, 94, field_5200)
        self.remote_region = FieldDefinition(94, 96, field_514)
        self.remote_sec_code = FieldDefinition(96, 97, field_54)
        self.remote_sub_code = FieldDefinition(97, 98, field_55)
        self.callsign = FieldDefinition(98, 123, field_5105)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(25, 26, field_516)
        self.application = FieldDefinition(26, 27, field_591)
        self.narrative = FieldDefinition(27, 87, field_5186)
        # RESERVED 36


class TimeIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(25, 26, field_516)
        self.application = FieldDefinition(26, 27, field_591)
        self.time_zone = FieldDefinition(27, 28, field_5131)
        self.notam = FieldDefinition(28, 29, field_5132)
        self.daylight_ind = FieldDefinition(29, 30, field_5138)
        self.op_time_1 = FieldDefinition(30, 40, field_5195)
        self.op_time_2 = FieldDefinition(40, 50, field_5195)
        self.op_time_3 = FieldDefinition(50, 60, field_5195)
        self.op_time_4 = FieldDefinition(60, 70, field_5195)
        self.op_time_5 = FieldDefinition(70, 80, field_5195)
        self.op_time_6 = FieldDefinition(80, 90, field_5195)
        self.op_time_7 = FieldDefinition(90, 100, field_5195)
        # RESERVED 23


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_tim = TimeIndices()
