from enum import Enum


class EActiveDirectoryForestDcComplianceStatus(str, Enum):
    NOTEVALUATED = "NotEvaluated"
    PROTECTED = "Protected"
    UNPROTECTED = "Unprotected"

    def __str__(self) -> str:
        return str(self.value)
