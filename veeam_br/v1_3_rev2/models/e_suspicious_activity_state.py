from enum import StrEnum


class ESuspiciousActivityState(StrEnum):
    CREATED = "Created"
    FALSEPOSITIVE = "FalsePositive"

    def __str__(self) -> str:
        return str(self.value)
