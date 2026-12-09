from enum import StrEnum


class EUnstructuredDataArchiveRetentionPolicyType(StrEnum):
    MONTHS = "Months"
    YEARS = "Years"

    def __str__(self) -> str:
        return str(self.value)
