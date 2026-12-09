from enum import Enum


class EOracleRmanCompressionMode(str, Enum):
    RMAN = "Rman"
    VEEAM = "Veeam"

    def __str__(self) -> str:
        return str(self.value)
