from enum import StrEnum


class EOracleRmanCompressionLevel(StrEnum):
    BASIC = "Basic"
    HIGH = "High"
    LOW = "Low"
    MEDIUM = "Medium"

    def __str__(self) -> str:
        return str(self.value)
