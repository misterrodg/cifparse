from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_514,
    field_531,
    field_532,
    field_575,
    field_5250,
    field_5251,
    field_5252,
    field_5253,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.point_id = FieldDefinition(6, 11, field_575)
        self.point_region = FieldDefinition(11, 13, field_514)
        self.point_sec_code = FieldDefinition(13, 14, field_54)
        self.point_sub_code = FieldDefinition(14, 15, field_55)
        self.art = FieldDefinition(15, 17, field_5250)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        # PAD 2
        self.dta_1 = FieldDefinition(19, 22, field_5251)
        self.alt_type_1 = FieldDefinition(22, 23, field_5252)
        self.alt_id_1 = FieldDefinition(23, 33, field_5253)
        # PAD 2
        self.dta_2 = FieldDefinition(35, 38, field_5251)
        self.alt_type_2 = FieldDefinition(38, 39, field_5252)
        self.alt_id_2 = FieldDefinition(39, 49, field_5253)
        # PAD 2
        self.dta_3 = FieldDefinition(51, 54, field_5251)
        self.alt_type_3 = FieldDefinition(54, 55, field_5252)
        self.alt_id_3 = FieldDefinition(55, 65, field_5253)
        # PAD 2
        self.dta_4 = FieldDefinition(67, 70, field_5251)
        self.alt_type_4 = FieldDefinition(70, 71, field_5252)
        self.alt_id_4 = FieldDefinition(71, 81, field_5253)
        # PAD 2
        self.dta_5 = FieldDefinition(83, 86, field_5251)
        self.alt_type_5 = FieldDefinition(86, 87, field_5252)
        self.alt_id_5 = FieldDefinition(87, 97, field_5253)
        # PAD 2
        self.dta_6 = FieldDefinition(99, 102, field_5251)
        self.alt_type_6 = FieldDefinition(102, 103, field_5252)
        self.alt_id_6 = FieldDefinition(103, 113, field_5253)
        # RESERVED 10


w_bas = BaseIndices()
w_pri = PrimaryIndices()
