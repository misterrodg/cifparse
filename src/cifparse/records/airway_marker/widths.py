from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_514,
    field_516,
    field_531,
    field_532,
    field_536,
    field_537,
    field_539,
    field_571,
    field_591,
    field_592,
    field_5100,
    field_5110,
    field_5111,
    field_5112,
    field_5113,
    field_5197,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        # PAD 7
        self.marker_id = FieldDefinition(13, 17, field_5110)
        # PAD 2
        self.marker_region = FieldDefinition(19, 21, field_514)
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
        self.marker_code = FieldDefinition(22, 26, field_5111)
        # PAD 1
        self.shape = FieldDefinition(27, 28, field_5112)
        self.environment_id = FieldDefinition(28, 29, field_5113)
        # PAD 3
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.true_bearing = FieldDefinition(51, 55, field_5100)
        # RESERVED 19
        self.mag_var = FieldDefinition(74, 79, field_539)
        self.fac_elev = FieldDefinition(79, 84, field_592)
        self.datum_code = FieldDefinition(84, 87, field_5197)
        # PAD 6
        self.marker_name = FieldDefinition(93, 123, field_571)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # RESERVED 100


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
