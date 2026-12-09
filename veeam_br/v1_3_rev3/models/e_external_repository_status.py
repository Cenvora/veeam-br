from enum import StrEnum


class EExternalRepositoryStatus(StrEnum):
    HEALTHY = "Healthy"
    OUTOFDATE = "OutOfDate"
    UNAVAILABLE = "Unavailable"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
