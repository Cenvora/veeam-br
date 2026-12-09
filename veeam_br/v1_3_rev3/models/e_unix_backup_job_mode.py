from enum import Enum


class EUnixBackupJobMode(str, Enum):
    CUSTOM = "Custom"
    ENTIREMACHINE = "EntireMachine"

    def __str__(self) -> str:
        return str(self.value)
