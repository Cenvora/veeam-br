from enum import Enum


class EMacBackupJobMode(str, Enum):
    CUSTOM = "Custom"
    USERDATA = "UserData"

    def __str__(self) -> str:
        return str(self.value)
