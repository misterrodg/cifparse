from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_513,
    field_514,
    field_516,
    field_531,
    field_532,
    field_536,
    field_537,
    field_539,
    field_541,
    field_542,
    field_543,
    field_561,
    field_582,
    field_591,
    field_5116,
    field_5152,
    field_5153,
    field_5196,
    field_5197,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.environment_id = FieldDefinition(6, 10, field_541)
        self.environment_region = FieldDefinition(10, 12, field_514)
        self.environment_sub_code = FieldDefinition(12, 13, field_55)
        self.waypoint_id = FieldDefinition(13, 18, field_513)
        # PAD 1
        self.waypoint_region = FieldDefinition(19, 21, field_514)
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
        # PAD 4
        self.type = FieldDefinition(26, 29, field_542)
        self.usage = FieldDefinition(29, 31, field_582)
        # PAD 1
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        # PAD 23
        self.mag_var = FieldDefinition(74, 79, field_539)
        # RESERVED 5
        self.datum_code = FieldDefinition(84, 87, field_5197)
        # PAD 8
        self.name_indicator = FieldDefinition(95, 98, field_5196)
        self.name_description = FieldDefinition(98, 123, field_543)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.notes = FieldDefinition(23, 92, field_561)
        # RESERVED 31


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


class PlanningContinuation(PrimaryIndices):
    def __init__(self):
        super().__init__()


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_pla = PlanningIndices()
