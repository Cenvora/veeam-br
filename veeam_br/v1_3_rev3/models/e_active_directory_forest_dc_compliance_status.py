from enum import StrEnum


class EActiveDirectoryForestDcComplianceStatus(StrEnum):
    NOTEVALUATED = "NotEvaluated"
    PROTECTED = "Protected"
    UNPROTECTED = "Unprotected"

    def __str__(self) -> str:
        return str(self.value)
