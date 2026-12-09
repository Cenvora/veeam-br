from enum import StrEnum


class EBackupIOControlLevel(StrEnum):
    HIGH = "High"
    HIGHEST = "Highest"
    LOW = "Low"
    LOWEST = "Lowest"
    MEDIUM = "Medium"

    def __str__(self) -> str:
        return str(self.value)
