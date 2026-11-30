from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_512,
    field_516,
    field_531,
    field_532,
    field_536,
    field_537,
    field_591,
    field_5116,
    field_5117,
    field_5118,
    field_5119,
    field_5120,
    field_5121,
    field_5122,
    field_5123,
    field_5124,
    field_5125,
    field_5134,
    field_5151,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.fir_uir_id = FieldDefinition(6, 10, field_5116)
        self.fir_uir_addr = FieldDefinition(10, 14, field_5151)
        self.fir_uir_ind = FieldDefinition(14, 15, field_5117)
        self.seq_no = FieldDefinition(15, 19, field_512)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(19, 20, field_516)
        self.adj_fir_id = FieldDefinition(20, 24, field_5116)
        self.adj_uir_id = FieldDefinition(24, 28, field_5116)
        self.rus = FieldDefinition(28, 29, field_5122)
        self.rua = FieldDefinition(29, 30, field_5123)
        self.entry = FieldDefinition(30, 31, field_5124)
        # PAD 1
        self.boundary_via = FieldDefinition(32, 34, field_5118)
        self.fir_uir_lat = FieldDefinition(34, 43, field_536)
        self.fir_uir_lon = FieldDefinition(43, 53, field_537)
        self.arc_lat = FieldDefinition(53, 62, field_536)
        self.arc_lon = FieldDefinition(62, 72, field_537)
        self.arc_dist = FieldDefinition(72, 76, field_5119)
        self.arc_bearing = FieldDefinition(76, 80, field_5120)
        self.fir_upper_limit = FieldDefinition(80, 85, field_5121)
        self.uir_lower_limit = FieldDefinition(85, 90, field_5121)
        self.uir_upper_limit = FieldDefinition(90, 95, field_5121)
        self.cruise_id = FieldDefinition(95, 97, field_5134)
        # PAD 1
        self.fir_uir_name = FieldDefinition(98, 123, field_5125)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(19, 20, field_516)
        self.application = FieldDefinition(20, 21, field_591)
        # RESERVED 102


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
