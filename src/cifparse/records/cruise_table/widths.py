from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_54,
    field_55,
    field_512,
    field_531,
    field_532,
    field_5134,
    field_5135,
    field_5136,
    field_5137,
    field_5165,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        # PAD 3
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.cruise_id = FieldDefinition(6, 8, field_5134)
        self.seq_no = FieldDefinition(8, 9, field_512)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.course_from = FieldDefinition(28, 32, field_5135)
        self.course_to = FieldDefinition(32, 36, field_5135)
        self.mt_ind = FieldDefinition(36, 37, field_5165)
        # PAD 2
        self.level_from_1 = FieldDefinition(39, 44, field_5136)
        self.vert_sep_1 = FieldDefinition(44, 49, field_5137)
        self.level_to_1 = FieldDefinition(49, 54, field_5136)
        self.level_from_2 = FieldDefinition(39, 44, field_5136)
        self.vert_sep_2 = FieldDefinition(44, 49, field_5137)
        self.level_to_2 = FieldDefinition(49, 54, field_5136)
        self.level_from_3 = FieldDefinition(39, 44, field_5136)
        self.vert_sep_3 = FieldDefinition(44, 49, field_5137)
        self.level_to_3 = FieldDefinition(49, 54, field_5136)
        self.level_from_4 = FieldDefinition(39, 44, field_5136)
        self.vert_sep_4 = FieldDefinition(44, 49, field_5137)
        self.level_to_4 = FieldDefinition(49, 54, field_5136)
        # RESERVED 24


w_bas = BaseIndices()
w_pri = PrimaryIndices()
