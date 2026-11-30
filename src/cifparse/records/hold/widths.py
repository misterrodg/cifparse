from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_513,
    field_514,
    field_516,
    field_530,
    field_531,
    field_532,
    field_541,
    field_560,
    field_561,
    field_562,
    field_563,
    field_564,
    field_565,
    field_591,
    field_5114,
    field_5127,
    field_5175,
    field_5204,
    field_5211,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.environment_id = FieldDefinition(6, 10, field_541)
        self.environment_region = FieldDefinition(10, 12, field_514)
        # PAD 15
        self.dup_ind = FieldDefinition(27, 29, field_5114)
        self.point_id = FieldDefinition(29, 34, field_513)
        self.point_region = FieldDefinition(34, 36, field_514)
        self.point_sec_code = FieldDefinition(36, 37, field_54)
        self.point_sub_code = FieldDefinition(37, 38, field_55)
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
        self.in_course = FieldDefinition(39, 43, field_562)
        self.turn_dir = FieldDefinition(43, 44, field_563)
        self.leg_length = FieldDefinition(44, 47, field_564)
        self.leg_time = FieldDefinition(47, 49, field_565)
        self.min_alt = FieldDefinition(49, 54, field_530)
        self.max_alt = FieldDefinition(54, 59, field_5127)
        self.hold_speed = FieldDefinition(59, 62, field_5175)
        self.rnp = FieldDefinition(62, 65, field_5211)
        self.arc_radius = FieldDefinition(65, 71, field_5204)
        # RESERVED 27
        self.hold_name = FieldDefinition(98, 123, field_560)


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
