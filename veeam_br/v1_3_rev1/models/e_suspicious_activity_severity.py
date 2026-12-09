from enum import StrEnum


class ESuspiciousActivitySeverity(StrEnum):
    CLEAN = "Clean"
    INFECTED = "Infected"
    INFORMATIVE = "Informative"
    SUSPICIOUS = "Suspicious"

    def __str__(self) -> str:
        return str(self.value)
