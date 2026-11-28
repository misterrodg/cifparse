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
    field_561,
    field_591,
    field_5130,
    field_5144,
    field_5145,
    field_5146,
    field_5147,
    field_5165,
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
        self.msa_center = FieldDefinition(13, 18, field_5144)
        self.msa_center_region = FieldDefinition(18, 20, field_514)
        self.msa_center_sec_code = FieldDefinition(20, 21, field_54)
        self.msa_center_sub_code = FieldDefinition(21, 22, field_55)
        self.mult_code = FieldDefinition(22, 23, field_5130)
        # RESERVED 15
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
        # PAD 3
        self.bearing_1 = FieldDefinition(42, 48, field_5146)
        self.min_alt_1 = FieldDefinition(48, 51, field_5147)
        self.radius_1 = FieldDefinition(51, 53, field_5145)
        self.bearing_2 = FieldDefinition(53, 59, field_5146)
        self.min_alt_2 = FieldDefinition(59, 62, field_5147)
        self.radius_2 = FieldDefinition(62, 64, field_5145)
        self.bearing_3 = FieldDefinition(64, 70, field_5146)
        self.min_alt_3 = FieldDefinition(70, 73, field_5147)
        self.radius_3 = FieldDefinition(73, 75, field_5145)
        self.bearing_4 = FieldDefinition(75, 81, field_5146)
        self.min_alt_4 = FieldDefinition(81, 84, field_5147)
        self.radius_4 = FieldDefinition(84, 86, field_5145)
        self.bearing_5 = FieldDefinition(86, 92, field_5146)
        self.min_alt_5 = FieldDefinition(92, 95, field_5147)
        self.radius_5 = FieldDefinition(95, 97, field_5145)
        self.bearing_6 = FieldDefinition(97, 103, field_5146)
        self.min_alt_6 = FieldDefinition(103, 106, field_5147)
        self.radius_6 = FieldDefinition(106, 108, field_5145)
        self.bearing_7 = FieldDefinition(108, 114, field_5146)
        self.min_alt_7 = FieldDefinition(114, 117, field_5147)
        self.radius_7 = FieldDefinition(117, 119, field_5145)
        self.mag_true = FieldDefinition(119, 120, field_5165)
        # PAD 3


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        self.notes = FieldDefinition(40, 109, field_561)
        # RESERVED 31


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
