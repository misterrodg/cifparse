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
    field_591,
    field_592,
    field_5101,
    field_5102,
    field_5103,
    field_5104,
    field_5105,
    field_5106,
    field_5117,
    field_5131,
    field_5132,
    field_5138,
    field_5151,
    field_5181,
    field_5182,
    field_5184,
    field_5189,
    field_5190,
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
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.fir_rdo_id = FieldDefinition(6, 10, field_5190)
        self.fir_uir_addr = FieldDefinition(10, 14, field_5151)
        self.fir_uir_ind = FieldDefinition(14, 15, field_5117)
        # PAD 3
        self.remote_site_name = FieldDefinition(18, 43, field_5189)
        self.comm_type = FieldDefinition(43, 46, field_5101)
        self.comm_freq = FieldDefinition(46, 53, field_5103)
        self.gt = FieldDefinition(53, 54, field_5182)
        self.freq_unit = FieldDefinition(54, 55, field_5104)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(55, 56, field_516)
        self.serv_ind = FieldDefinition(56, 59, field_5106)
        self.radar = FieldDefinition(59, 60, field_5102)
        self.modulation = FieldDefinition(60, 61, field_5198)
        self.sig_em = FieldDefinition(61, 62, field_5199)
        self.lat = FieldDefinition(62, 71, field_536)
        self.lon = FieldDefinition(71, 81, field_537)
        self.mag_var = FieldDefinition(81, 86, field_539)
        self.fac_elev = FieldDefinition(86, 91, field_592)
        self.h24_ind = FieldDefinition(91, 92, field_5181)
        self.alt_desc = FieldDefinition(92, 93, field_529)
        self.alt_1 = FieldDefinition(93, 98, field_5184)
        self.alt_2 = FieldDefinition(98, 103, field_5184)
        self.remote_fac = FieldDefinition(103, 107, field_5200)
        self.remote_region = FieldDefinition(107, 109, field_514)
        self.remote_sec_code = FieldDefinition(109, 110, field_54)
        self.remote_sub_code = FieldDefinition(119, 111, field_55)
        # RESERVED 12


class CombinedIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(55, 56, field_516)
        self.application = FieldDefinition(56, 57, field_591)
        self.time_zone = FieldDefinition(57, 58, field_5131)
        self.notam = FieldDefinition(58, 59, field_5132)
        self.daylight_ind = FieldDefinition(59, 60, field_5138)
        self.op_time = FieldDefinition(60, 70, field_5195)
        # RESERVED 23
        self.callsign = FieldDefinition(93, 123, field_5105)


class TimeIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(55, 56, field_516)
        self.application = FieldDefinition(56, 57, field_591)
        # PAD 3
        self.op_time_1 = FieldDefinition(60, 70, field_5195)
        self.op_time_2 = FieldDefinition(70, 80, field_5195)
        self.op_time_3 = FieldDefinition(80, 90, field_5195)
        self.op_time_4 = FieldDefinition(90, 100, field_5195)
        self.op_time_5 = FieldDefinition(100, 110, field_5195)
        self.op_time_6 = FieldDefinition(110, 120, field_5195)
        # RESERVED 3


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_com = CombinedIndices()
w_tim = TimeIndices()
