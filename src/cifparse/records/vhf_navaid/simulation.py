from cifparse.functions.field import extract_field

from .base import Base
from .widths import w_sim


class Simulation(Base):
    cont_rec_no: int
    application: str
    fac_char: str
    d_mag_var: float
    fac_elev: int

    def __init__(self):
        super().__init__("vhf_simulation")
        self.cont_rec_no = None
        self.application = None
        self.fac_char = None
        self.d_mag_var = None
        self.fac_elev = None

    def __repr__(self):
        return f"{self.__class__.__name__}: {self.vhf_id}, {self.fac_char}"

    def from_line(self, line: str) -> "Simulation":
        super().from_line(line)
        self.cont_rec_no = extract_field(line, w_sim.cont_rec_no)
        self.application = extract_field(line, w_sim.application)
        self.fac_char = extract_field(line, w_sim.fac_char)
        self.d_mag_var = extract_field(line, w_sim.d_mag_var)
        self.fac_elev = extract_field(line, w_sim.fac_elev)
        return self

    def ordered_fields(self) -> list:
        result = []
        result.extend(super().ordered_leading())
        result.extend(
            [
                "cont_rec_no",
                "application",
                "fac_char",
                "d_mag_var",
                "fac_elev",
            ]
        )
        result.extend(super().ordered_trailing())
        return result
