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
    field_561,
    field_591,
    field_5146,
    field_5147,
    field_5165,
    field_5271,
    field_5272,
    field_5273,
    field_5274,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.heliport_id = FieldDefinition(6, 10, field_56)
        self.heliport_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.iap_id = FieldDefinition(13, 19, field_510)
        self.taa_si = FieldDefinition(19, 20, field_5272)
        self.procedure_turn = FieldDefinition(20, 24, field_5271)
        # PAD 5
        self.iaf_point_id = FieldDefinition(29, 34, field_5273)
        self.iaf_point_region = FieldDefinition(34, 36, field_514)
        self.iaf_point_sec_code = FieldDefinition(36, 37, field_54)
        self.iaf_point_sub_code = FieldDefinition(37, 38, field_55)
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
        # PAD 1
        self.mag_true = FieldDefinition(40, 41, field_5165)
        self.radius_1 = FieldDefinition(41, 45, field_5274)
        self.bearing_1 = FieldDefinition(45, 51, field_5146)
        self.min_alt_1 = FieldDefinition(51, 54, field_5147)
        self.radius_2 = FieldDefinition(54, 58, field_5274)
        self.bearing_2 = FieldDefinition(58, 64, field_5146)
        self.min_alt_2 = FieldDefinition(64, 67, field_5147)
        self.radius_3 = FieldDefinition(67, 71, field_5274)
        self.bearing_3 = FieldDefinition(71, 77, field_5146)
        self.min_alt_3 = FieldDefinition(77, 80, field_5147)
        self.radius_4 = FieldDefinition(80, 84, field_5274)
        self.bearing_4 = FieldDefinition(84, 90, field_5146)
        self.min_alt_4 = FieldDefinition(90, 93, field_5147)
        self.radius_5 = FieldDefinition(93, 97, field_5274)
        self.bearing_5 = FieldDefinition(97, 103, field_5146)
        self.min_alt_5 = FieldDefinition(103, 106, field_5147)
        self.radius_6 = FieldDefinition(106, 110, field_5274)
        self.bearing_6 = FieldDefinition(110, 116, field_5146)
        self.min_alt_6 = FieldDefinition(116, 119, field_5147)
        # PAD 3


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.notes = FieldDefinition(40, 109, field_561)
        # RESERVED 14


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
