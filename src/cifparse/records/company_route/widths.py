from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_512,
    field_514,
    field_531,
    field_532,
    field_575,
    field_576,
    field_577,
    field_578,
    field_583,
    field_584,
    field_585,
    field_586,
    field_587,
    field_588,
    field_589,
    field_5148,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.from_1 = FieldDefinition(6, 11, field_575)
        # PAD 1
        self.from_region_1 = FieldDefinition(12, 14, field_514)
        self.from_sec_code_1 = FieldDefinition(14, 15, field_54)
        self.from_sub_code_1 = FieldDefinition(15, 16, field_55)
        self.from_2 = FieldDefinition(16, 21, field_575)
        # PAD 1
        self.from_region_2 = FieldDefinition(22, 24, field_514)
        self.from_sec_code_2 = FieldDefinition(24, 25, field_54)
        self.from_sub_code_2 = FieldDefinition(25, 26, field_55)
        self.company_route_id = FieldDefinition(26, 36, field_576)
        self.seq_no = FieldDefinition(36, 39, field_512)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.via = FieldDefinition(39, 42, field_577)
        self.path_id = FieldDefinition(42, 48, field_578)
        self.path_area = FieldDefinition(48, 51, field_53)
        self.to_1 = FieldDefinition(51, 57, field_583)
        self.to_region_1 = FieldDefinition(57, 59, field_514)
        self.to_sec_code_1 = FieldDefinition(59, 60, field_54)
        self.to_sub_code_1 = FieldDefinition(60, 61, field_55)
        self.runway_transition = FieldDefinition(61, 66, field_584)
        self.enroute_transition = FieldDefinition(66, 71, field_585)
        # PAD 1
        self.cruise_altitude = FieldDefinition(72, 77, field_586)
        self.term_alt_ref = FieldDefinition(77, 81, field_587)
        self.term_alt_region = FieldDefinition(81, 83, field_514)
        self.alt_dist = FieldDefinition(83, 87, field_588)
        self.cost_index = FieldDefinition(87, 90, field_589)
        self.enrt_alt_ref = FieldDefinition(90, 94, field_5148)
        # RESERVED 29


w_bas = BaseIndices()
w_pri = PrimaryIndices()
