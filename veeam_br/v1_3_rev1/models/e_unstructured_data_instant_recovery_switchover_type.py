from enum import StrEnum


class EUnstructuredDataInstantRecoverySwitchoverType(StrEnum):
    AUTO = "Auto"
    MANUAL = "Manual"
    SCHEDULED = "Scheduled"

    def __str__(self) -> str:
        return str(self.value)
