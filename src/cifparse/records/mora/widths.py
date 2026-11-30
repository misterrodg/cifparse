from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_54,
    field_55,
    field_531,
    field_532,
    field_5141,
    field_5142,
    field_5143,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        # PAD 3
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        # PAD 7
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.start_lat = FieldDefinition(13, 16, field_5141)
        self.start_lon = FieldDefinition(16, 20, field_5142)
        # PAD 10
        self.mora_1 = FieldDefinition(30, 33, field_5143)
        self.mora_2 = FieldDefinition(33, 36, field_5143)
        self.mora_3 = FieldDefinition(36, 39, field_5143)
        self.mora_4 = FieldDefinition(39, 42, field_5143)
        self.mora_5 = FieldDefinition(42, 45, field_5143)
        self.mora_6 = FieldDefinition(45, 48, field_5143)
        self.mora_7 = FieldDefinition(48, 51, field_5143)
        self.mora_8 = FieldDefinition(51, 54, field_5143)
        self.mora_9 = FieldDefinition(54, 57, field_5143)
        self.mora_10 = FieldDefinition(57, 60, field_5143)
        self.mora_11 = FieldDefinition(60, 63, field_5143)
        self.mora_12 = FieldDefinition(63, 66, field_5143)
        self.mora_13 = FieldDefinition(66, 69, field_5143)
        self.mora_14 = FieldDefinition(69, 72, field_5143)
        self.mora_15 = FieldDefinition(72, 75, field_5143)
        self.mora_16 = FieldDefinition(75, 78, field_5143)
        self.mora_17 = FieldDefinition(78, 81, field_5143)
        self.mora_18 = FieldDefinition(81, 84, field_5143)
        self.mora_19 = FieldDefinition(84, 87, field_5143)
        self.mora_20 = FieldDefinition(87, 90, field_5143)
        self.mora_21 = FieldDefinition(90, 93, field_5143)
        self.mora_22 = FieldDefinition(93, 96, field_5143)
        self.mora_23 = FieldDefinition(96, 99, field_5143)
        self.mora_24 = FieldDefinition(99, 102, field_5143)
        self.mora_25 = FieldDefinition(102, 105, field_5143)
        self.mora_26 = FieldDefinition(105, 108, field_5143)
        self.mora_27 = FieldDefinition(108, 111, field_5143)
        self.mora_28 = FieldDefinition(111, 114, field_5143)
        self.mora_29 = FieldDefinition(114, 117, field_5143)
        self.mora_30 = FieldDefinition(117, 120, field_5143)
        # RESERVED 3


w_bas = BaseIndices()
w_pri = PrimaryIndices()
