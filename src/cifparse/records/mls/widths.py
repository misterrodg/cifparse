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
    field_536,
    field_537,
    field_539,
    field_544,
    field_546,
    field_548,
    field_549,
    field_550,
    field_552,
    field_567,
    field_574,
    field_580,
    field_591,
    field_593,
    field_594,
    field_595,
    field_5166,
    field_5167,
    field_5168,
    field_5169,
    field_5172,
    field_5173,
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
        self.mls_id = FieldDefinition(13, 17, field_544)
        self.cat = FieldDefinition(17, 18, field_580)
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
        self.channel = FieldDefinition(22, 25, field_5166)
        # PAD 2
        self.runway_id = FieldDefinition(27, 32, field_546)
        self.mls_lat = FieldDefinition(32, 41, field_536)
        self.mls_lon = FieldDefinition(41, 51, field_537)
        self.mls_bearing = FieldDefinition(51, 55, field_5167)
        self.el_lat = FieldDefinition(55, 64, field_536)
        self.el_lon = FieldDefinition(64, 74, field_537)
        self.mls_dist = FieldDefinition(74, 78, field_548)
        # Doc shows 5167, but that is bearing. LOC uses 548 for similar.
        self.plus_minus = FieldDefinition(78, 79, field_549)
        self.el_thr_dist = FieldDefinition(79, 83, field_550)
        self.pro_right = FieldDefinition(83, 86, field_5168)
        self.pro_left = FieldDefinition(86, 89, field_5168)
        self.cov_right = FieldDefinition(89, 92, field_5172)
        self.cov_left = FieldDefinition(92, 95, field_5172)
        self.el_angle = FieldDefinition(95, 98, field_5169)
        self.mag_var = FieldDefinition(98, 103, field_539)
        self.el_elevation = FieldDefinition(103, 108, field_574)
        self.nom_el_angle = FieldDefinition(108, 112, field_5173)
        self.min_el_angle = FieldDefinition(112, 115, field_552)
        self.support_fac = FieldDefinition(115, 119, field_533)
        self.support_region = FieldDefinition(119, 121, field_514)
        self.support_sec_code = FieldDefinition(121, 122, field_54)
        self.support_sub_code = FieldDefinition(122, 123, field_55)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(21, 22, field_516)
        self.application = FieldDefinition(22, 23, field_591)
        # PAD 4
        self.fac_char = FieldDefinition(27, 32, field_593)
        self.baz_lat = FieldDefinition(32, 41, field_536)
        self.baz_lon = FieldDefinition(41, 51, field_537)
        self.baz_mag_bearing = FieldDefinition(51, 55, field_5167)
        self.dp_lat = FieldDefinition(55, 64, field_536)
        self.dp_lon = FieldDefinition(64, 74, field_537)
        self.baz_dist = FieldDefinition(74, 78, field_548)
        # Doc shows 5167, but that is bearing. LOC uses 548 for similar.
        self.plus_minus = FieldDefinition(78, 79, field_549)
        # PAD 4
        self.pro_right = FieldDefinition(83, 86, field_5168)
        self.pro_left = FieldDefinition(86, 89, field_5168)
        self.cov_right = FieldDefinition(89, 92, field_5172)
        self.cov_left = FieldDefinition(92, 95, field_5172)
        self.baz_true_bearing = FieldDefinition(95, 100, field_594)
        self.baz_source = FieldDefinition(100, 101, field_595)
        self.az_true_bearing = FieldDefinition(101, 106, field_594)
        self.az_source = FieldDefinition(106, 107, field_595)
        self.tch = FieldDefinition(107, 109, field_567)
        # RESERVED 14


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
