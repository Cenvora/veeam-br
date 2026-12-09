from enum import StrEnum


class EVirusDetectionAction(StrEnum):
    ABORTRECOVERY = "AbortRecovery"
    DISABLENETWORK = "DisableNetwork"
    IGNORE = "Ignore"

    def __str__(self) -> str:
        return str(self.value)
