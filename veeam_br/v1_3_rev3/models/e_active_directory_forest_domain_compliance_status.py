from enum import StrEnum


class EActiveDirectoryForestDomainComplianceStatus(StrEnum):
    NOTEVALUATED = "NotEvaluated"
    PROTECTED = "Protected"
    UNPROTECTED = "Unprotected"

    def __str__(self) -> str:
        return str(self.value)
