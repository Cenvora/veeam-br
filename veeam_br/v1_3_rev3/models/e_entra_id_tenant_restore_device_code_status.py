from enum import StrEnum


class EEntraIdTenantRestoreDeviceCodeStatus(StrEnum):
    FAILURE = "Failure"
    PENDING = "Pending"
    SUCCESS = "Success"

    def __str__(self) -> str:
        return str(self.value)
