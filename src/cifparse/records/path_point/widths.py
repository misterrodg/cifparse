from cifparse.records.field_definition import FieldDefinition
from cifparse.functions.record import (
    field_52,
    field_53,
    field_54,
    field_55,
    field_56,
    field_510,
    field_514,
    field_516,
    field_531,
    field_532,
    field_546,
    field_591,
    field_5223,
    field_5224,
    field_5225,
    field_5226,
    field_5227,
    field_5228,
    field_5229,
    field_5244,
    field_5255,
    field_5256,
    field_5257,
    field_5258,
    field_5259,
    field_5262,
    field_5263,
    field_5264,
    field_5265,
    field_5266,
    field_5267,
    field_5268,
    field_5269,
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
        self.approach_id = FieldDefinition(13, 19, field_510)
        self.surface_id = FieldDefinition(19, 24, field_546)
        self.ops_type = FieldDefinition(24, 26, field_5223)
        #
        # OTHER
        # FIELDS
        #
        self.record_number = FieldDefinition(123, 128, field_531)
        self.cycle_data = FieldDefinition(128, 132, field_532)


class PrimaryIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(26, 27, field_516)
        self.route_ind = FieldDefinition(27, 28, field_5224)
        self.sbas_spi = FieldDefinition(28, 30, field_5255)
        self.ref_path_data_sel = FieldDefinition(30, 32, field_5256)
        self.ref_path_data_id = FieldDefinition(32, 36, field_5257)
        self.app_pd = FieldDefinition(36, 37, field_5258)
        self.ltp_lat = FieldDefinition(37, 48, field_5267)
        self.ltp_lon = FieldDefinition(48, 60, field_5268)
        self.ltp_ellipsoid_height = FieldDefinition(60, 66, field_5225)
        self.gpa = FieldDefinition(66, 70, field_5226)
        self.fpap_lat = FieldDefinition(70, 81, field_5267)
        self.fpap_lon = FieldDefinition(81, 93, field_5268)
        self.course_width = FieldDefinition(93, 98, field_5228)
        self.length_offset = FieldDefinition(98, 102, field_5259)
        self.path_point_tch = FieldDefinition(102, 108, field_5265)
        self.tch_ind = FieldDefinition(108, 109, field_5266)
        self.hal = FieldDefinition(109, 112, field_5263)
        self.val = FieldDefinition(112, 115, field_5264)
        self.crc = FieldDefinition(115, 123, field_5229)


class ContinuationIndices(BaseIndices):
    def __init__(self):
        super().__init__()
        self.cont_rec_no = FieldDefinition(26, 27, field_516)
        self.application = FieldDefinition(27, 28, field_591)
        self.fpap_ell_hgt = FieldDefinition(28, 34, field_5225)
        self.fpap_ort_hgt = FieldDefinition(34, 40, field_5227)
        self.ltp_ort_hgt = FieldDefinition(40, 46, field_5227)
        self.app_type_id = FieldDefinition(46, 56, field_5262)
        self.gnss_ch_no = FieldDefinition(56, 61, field_5244)
        # PAD 10
        self.hpc = FieldDefinition(71, 74, field_5269)
        # RESERVED 49


w_bas = BaseIndices()
w_pri = PrimaryIndices()
w_con = ContinuationIndices()
