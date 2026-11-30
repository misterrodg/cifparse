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
    field_536,
    field_537,
    field_544,
    field_546,
    field_557,
    field_558,
    field_559,
    field_561,
    field_567,
    field_568,
    field_569,
    field_579,
    field_580,
    field_591,
    field_594,
    field_595,
    field_597,
    field_598,
    field_5109,
    field_5212,
    field_5225,
    field_5270,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        # PAD 1
        self.airport_id = FieldDefinition(6, 10, field_56)
        self.airport_region = FieldDefinition(10, 12, field_514)
        self.sub_code = FieldDefinition(12, 13, field_55)
        self.runway_id = FieldDefinition(13, 18, field_546)
        # PAD 3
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
        self.length = FieldDefinition(22, 27, field_557)
        self.bearing = FieldDefinition(27, 31, field_558)
        # PAD 1
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        self.gradient = FieldDefinition(51, 56, field_5212)
        # PAD 4
        self.ellipsoidal_height = FieldDefinition(60, 66, field_5225)
        self.threshold_elevation = FieldDefinition(66, 71, field_568)
        self.displaced_threshold = FieldDefinition(71, 75, field_569)
        self.tch = FieldDefinition(75, 77, field_567)
        self.width = FieldDefinition(77, 80, field_5109)
        self.tch_id = FieldDefinition(80, 81, field_5270)
        self.ls_ident_1 = FieldDefinition(81, 85, field_544)
        self.cat_1 = FieldDefinition(85, 86, field_580)
        self.stopway = FieldDefinition(86, 90, field_579)
        self.ls_ident_2 = FieldDefinition(90, 94, field_544)
        self.cat_2 = FieldDefinition(94, 95, field_580)
        # RESERVED 6
        self.description = FieldDefinition(101, 123, field_559)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        self.notes = FieldDefinition(23, 92, field_561)
        # RESERVED 31


class SimulationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # PAD 28
        self.true_bearing = FieldDefinition(51, 56, field_594)
        self.source = FieldDefinition(56, 57, field_595)
        # PAD 8
        self.location = FieldDefinition(65, 66, field_598)
        self.tdz_elev = FieldDefinition(66, 71, field_597)
        # RESERVED 52


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_sim = SimulationIndices()
