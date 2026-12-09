from enum import StrEnum


class ECreatingSuspiciousActivitySeverity(StrEnum):
    INFECTED = "Infected"
    SUSPICIOUS = "Suspicious"

    def __str__(self) -> str:
        return str(self.value)
