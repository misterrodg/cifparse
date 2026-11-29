from .record_base import RecordBase

from .company_route.primary import Primary

class CompanyRoute(RecordBase):
    primary: Primary | None

    def __init__(self, company_route_line: str):
        self.primary = None

        primary = Primary()
        self.primary = primary.from_line(company_route_line)

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        return f"\n{self.__class__.__name__}{pri}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
        }
