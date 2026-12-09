from enum import Enum


class EOracleRmanCompressionLevel(str, Enum):
    BASIC = "Basic"
    HIGH = "High"
    LOW = "Low"
    MEDIUM = "Medium"

    def __str__(self) -> str:
        return str(self.value)
