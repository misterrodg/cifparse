from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_58,
    field_512,
    field_516,
    field_531,
    field_532,
    field_591,
    field_5218,
    field_5219,
    field_5220,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.table_id = FieldDefinition(6, 8, field_5218)
        self.seq_no = FieldDefinition(8, 9, field_512)
        self.geo_entity = FieldDefinition(9, 38, field_5219)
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
        self.pref_route_id_1 = FieldDefinition(40, 50, field_58)
        self.et_ind_1 = FieldDefinition(50, 52, field_5220)
        self.pref_route_id_2 = FieldDefinition(52, 62, field_58)
        self.et_ind_2 = FieldDefinition(62, 64, field_5220)
        self.pref_route_id_3 = FieldDefinition(64, 74, field_58)
        self.et_ind_3 = FieldDefinition(74, 76, field_5220)
        self.pref_route_id_4 = FieldDefinition(76, 86, field_58)
        self.et_ind_4 = FieldDefinition(86, 88, field_5220)
        self.pref_route_id_5 = FieldDefinition(88, 98, field_58)
        self.et_ind_5 = FieldDefinition(98, 100, field_5220)
        self.pref_route_id_6 = FieldDefinition(100, 110, field_58)
        self.et_ind_6 = FieldDefinition(100, 102, field_5220)
        # PAD 11


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(38, 39, field_516)
        self.application = FieldDefinition(39, 40, field_591)
        # RESERVED 83


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
