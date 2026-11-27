from cifparse.functions.field import extract_field

from .base import Base
from .widths import w_sim


class Simulation(Base):
    cont_rec_no: int
    application: str
    true_bearing: float
    source: str
    location: str
    tdz_elev: int

    def __init__(self):
        super().__init__("runway_simulations")
        self.cont_rec_no = None
        self.application = None
        self.true_bearing = None
        self.source = None
        self.location = None
        self.tdz_elev = None

    def __repr__(self):
        return f"{self.__class__.__name__}: {self.airport_id}, {self.runway_id}"

    def from_line(self, line: str) -> "Simulation":
        super().from_line(line)
        self.cont_rec_no = extract_field(line, w_sim.cont_rec_no)
        self.application = extract_field(line, w_sim.application)
        self.true_bearing = extract_field(line, w_sim.true_bearing)
        self.source = extract_field(line, w_sim.source)
        self.location = extract_field(line, w_sim.location)
        self.tdz_elev = extract_field(line, w_sim.tdz_elev)
        return self

    def ordered_fields(self) -> list:
        result = []
        result.extend(super().ordered_leading())
        result.extend(
            [
                "cont_rec_no",
                "application",
                "true_bearing",
                "source",
                "location",
                "tdz_elev",
            ]
        )
        result.extend(super().ordered_trailing())
        return result
