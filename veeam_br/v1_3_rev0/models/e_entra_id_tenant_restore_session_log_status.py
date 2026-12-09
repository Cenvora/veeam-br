from enum import StrEnum


class EEntraIdTenantRestoreSessionLogStatus(StrEnum):
    FAILED = "Failed"
    RUNNING = "Running"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
