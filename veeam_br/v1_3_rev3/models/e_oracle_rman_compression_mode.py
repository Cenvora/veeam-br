from enum import StrEnum


class EOracleRmanCompressionMode(StrEnum):
    RMAN = "Rman"
    VEEAM = "Veeam"

    def __str__(self) -> str:
        return str(self.value)
