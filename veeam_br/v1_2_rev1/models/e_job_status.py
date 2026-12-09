from enum import StrEnum


class EJobStatus(StrEnum):
    DISABLED = "disabled"
    INACTIVE = "inactive"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
