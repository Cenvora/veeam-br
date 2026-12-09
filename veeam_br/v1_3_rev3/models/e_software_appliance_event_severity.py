from enum import StrEnum


class ESoftwareApplianceEventSeverity(StrEnum):
    INFO = "Info"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
