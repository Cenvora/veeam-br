from enum import Enum


class ESoftwareApplianceEventSeverity(str, Enum):
    INFO = "Info"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
