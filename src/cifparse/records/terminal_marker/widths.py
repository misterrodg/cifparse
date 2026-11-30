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
    field_533,
    field_534,
    field_535,
    field_536,
    field_537,
    field_539,
    field_544,
    field_546,
    field_591,
    field_592,
    field_593,
    field_599,
    field_5100,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.facility_id = FieldDefinition(6, 10, field_56)
        self.facility_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.loc_id = FieldDefinition(13, 17, field_544)
        self.marker_type = FieldDefinition(17, 20, field_599)
        # PAD 1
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
        self.runway_id = FieldDefinition(27, 32, field_546)
        self.marker_lat = FieldDefinition(32, 41, field_536)
        self.marker_lon = FieldDefinition(41, 51, field_537)
        self.true_bearing = FieldDefinition(51, 55, field_5100)
        self.locator_lat = FieldDefinition(55, 64, field_536)
        self.locator_lon = FieldDefinition(64, 74, field_537)
        self.locator_class = FieldDefinition(74, 79, field_535)
        self.locator_fac_char = FieldDefinition(79, 84, field_593)
        self.locator_id = FieldDefinition(84, 88, field_533)
        # PAD 2
        self.mag_var = FieldDefinition(90, 95, field_539)
        # PAD 2
        self.fac_elev = FieldDefinition(97, 102, field_592)
        # RESERVED 21


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # RESERVED 100


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
