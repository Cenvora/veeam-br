from enum import StrEnum


class ESapHanaBackupMode(StrEnum):
    DIFFERENTIAL = "Differential"
    INCREMENTAL = "Incremental"

    def __str__(self) -> str:
        return str(self.value)
