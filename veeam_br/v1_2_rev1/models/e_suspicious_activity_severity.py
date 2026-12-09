from enum import StrEnum


class ESuspiciousActivitySeverity(StrEnum):
    CLEAN = "Clean"
    INFECTED = "Infected"
    SUSPICIOUS = "Suspicious"

    def __str__(self) -> str:
        return str(self.value)
