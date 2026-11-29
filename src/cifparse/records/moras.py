from .record_base import RecordBase

from .mora.primary import Primary

class MORA(RecordBase):
    primary: Primary | None

    def __init__(self, mora_line: str):
        self.primary = None

        primary = Primary()
        self.primary = primary.from_line(mora_line)

    def __repr__(self):
        pri = ": primary: {{...}}" if self.primary else ""
        return f"\n{self.__class__.__name__}{pri}"

    def to_dict(self) -> dict:
        return {
            "primary": self.primary.to_dict(),
        }
