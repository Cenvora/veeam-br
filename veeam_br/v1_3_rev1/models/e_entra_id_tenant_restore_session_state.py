from enum import StrEnum


class EEntraIdTenantRestoreSessionState(StrEnum):
    CANCELED = "Canceled"
    FAILED = "Failed"
    NEVEREXECUTED = "NeverExecuted"
    PENDING = "Pending"
    RUNNING = "Running"
    STOPPING = "Stopping"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
