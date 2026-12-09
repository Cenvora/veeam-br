from enum import Enum


class EOracleRmanBackupMode(str, Enum):
    CUMULATIVE = "Cumulative"
    DIFFERENTIAL = "Differential"

    def __str__(self) -> str:
        return str(self.value)
