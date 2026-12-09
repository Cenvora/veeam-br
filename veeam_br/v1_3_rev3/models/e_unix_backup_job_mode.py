from enum import StrEnum


class EUnixBackupJobMode(StrEnum):
    CUSTOM = "Custom"
    ENTIREMACHINE = "EntireMachine"

    def __str__(self) -> str:
        return str(self.value)
