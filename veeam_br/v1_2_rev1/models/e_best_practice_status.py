from enum import StrEnum


class EBestPracticeStatus(StrEnum):
    ANALYZING = "Analyzing"
    NONE = "None"
    OK = "OK"
    SUPPRESSED = "Suppressed"
    UNABLETOCHECK = "UnableToCheck"
    VIOLATION = "Violation"

    def __str__(self) -> str:
        return str(self.value)
