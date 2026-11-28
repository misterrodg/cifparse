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
    field_561,
    field_571,
    field_591,
    field_592,
    field_593,
    field_5116,
    field_5152,
    field_5153,
    field_5197,
)

class BaseIndices:
    def __init__(self):
        self.st = FieldDefinition(0, 1, field_52)
        self.area = FieldDefinition(1, 4, field_53)
        self.sec_code = FieldDefinition(4, 5, field_54)
        self.sub_code = FieldDefinition(5, 6, field_55)
        self.airport_id = FieldDefinition(6, 10, field_56)
        self.airport_region = FieldDefinition(10, 12, field_514)
        # PAD 1
        self.ndb_id = FieldDefinition(13, 17, field_533)
        # PAD 2
        self.ndb_region = FieldDefinition(19, 21, field_514)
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
        self.nav_class = FieldDefinition(27, 32, field_535)
        self.lat = FieldDefinition(32, 41, field_536)
        self.lon = FieldDefinition(41, 51, field_537)
        # PAD 23
        self.mag_var = FieldDefinition(74, 79, field_539)
        # PAD 6
        # RESERVED 5
        self.datum_code = FieldDefinition(90, 93, field_5197)
        self.ndb_name = FieldDefinition(93, 123, field_571)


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
        # PAD 4
        self.fac_char = FieldDefinition(27, 32, field_593)
        # PAD 47
        self.fac_elev = FieldDefinition(79, 84, field_592)
        # RESERVED 39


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


class PlanningContinuationIndices(PrimaryIndices):
    def __init__(self):
        super().__init__()


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
w_sim = SimulationIndices()
w_pla = PlanningIndices()
w_plc = PlanningContinuationIndices()
