from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_514,
    field_516,
    field_531,
    field_532,
    field_536,
    field_537,
    field_539,
    field_544,
    field_546,
    field_547,
    field_552,
    field_574,
    field_580,
    field_591,
    field_5197,
    field_5243,
    field_5244,
    field_5245,
    field_5246,
    field_5247,
    field_5248,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.fac_id = FieldDefinition(6, 10, field_56)
        self.fac_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.gls_ref_id = FieldDefinition(13, 17, field_544)
        self.gls_cat = FieldDefinition(17, 18, field_580)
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
        self.gls_channel = FieldDefinition(22, 27, field_5244)
        self.runway_id = FieldDefinition(27, 32, field_546)
        # PAD 19
        self.gls_bearing = FieldDefinition(51, 55, field_547)
        self.station_lat = FieldDefinition(55, 64, field_536)
        self.station_lon = FieldDefinition(64, 74, field_537)
        self.gls_id = FieldDefinition(74, 78, field_5243)
        # PAD 5
        self.svc_vol = FieldDefinition(83, 85, field_5245)
        self.tdma_slots = FieldDefinition(85, 87, field_5246)
        self.min_elev_angle = FieldDefinition(87, 90, field_552)
        self.mag_var = FieldDefinition(90, 95, field_539)
        # RESERVED 2
        self.station_elev = FieldDefinition(97, 102, field_574)
        self.datum_code = FieldDefinition(102, 105, field_5197)
        self.station_type = FieldDefinition(105, 108, field_5247)
        # PAD 2
        self.wgs84_elev = FieldDefinition(110, 115, field_5248)
        # PAD 8


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # RESERVED 100


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
