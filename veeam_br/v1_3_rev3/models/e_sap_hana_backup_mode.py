from enum import Enum


class ESapHanaBackupMode(str, Enum):
    DIFFERENTIAL = "Differential"
    INCREMENTAL = "Incremental"

    def __str__(self) -> str:
        return str(self.value)
