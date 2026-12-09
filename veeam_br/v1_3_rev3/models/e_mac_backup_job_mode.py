from enum import StrEnum


class EMacBackupJobMode(StrEnum):
    CUSTOM = "Custom"
    USERDATA = "UserData"

    def __str__(self) -> str:
        return str(self.value)
