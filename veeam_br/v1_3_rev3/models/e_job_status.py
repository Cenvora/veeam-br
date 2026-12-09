from enum import StrEnum


class EJobStatus(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    IDLE = "Idle"
    INACTIVE = "Inactive"
    RUNNING = "Running"
    STARTING = "Starting"
    STOPPED = "Stopped"
    STOPPING = "Stopping"

    def __str__(self) -> str:
        return str(self.value)
