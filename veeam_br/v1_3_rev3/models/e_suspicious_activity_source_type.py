from enum import StrEnum


class ESuspiciousActivitySourceType(StrEnum):
    EXTERNAL = "External"
    INTERNALVEEAMDETECTOR = "InternalVeeamDetector"
    MANUAL = "Manual"
    MARKASCLEANEVENT = "MarkAsCleanEvent"

    def __str__(self) -> str:
        return str(self.value)
