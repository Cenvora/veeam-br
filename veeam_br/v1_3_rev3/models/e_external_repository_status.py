from enum import Enum


class EExternalRepositoryStatus(str, Enum):
    HEALTHY = "Healthy"
    OUTOFDATE = "OutOfDate"
    UNAVAILABLE = "Unavailable"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
