from enum import StrEnum


class EOracleRmanBackupMode(StrEnum):
    CUMULATIVE = "Cumulative"
    DIFFERENTIAL = "Differential"

    def __str__(self) -> str:
        return str(self.value)
