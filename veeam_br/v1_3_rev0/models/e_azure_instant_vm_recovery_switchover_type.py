from enum import StrEnum


class EAzureInstantVMRecoverySwitchoverType(StrEnum):
    AUTO = "Auto"
    MANUAL = "Manual"
    SCHEDULED = "Scheduled"

    def __str__(self) -> str:
        return str(self.value)
