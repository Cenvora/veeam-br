from enum import StrEnum


class EVolumeRestoreHostType(StrEnum):
    AGENT = "Agent"
    RECOVERYAPPLIANCE = "RecoveryAppliance"

    def __str__(self) -> str:
        return str(self.value)
