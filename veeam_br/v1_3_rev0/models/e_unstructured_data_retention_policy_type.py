from enum import StrEnum


class EUnstructuredDataRetentionPolicyType(StrEnum):
    DAYS = "Days"
    MONTHS = "Months"

    def __str__(self) -> str:
        return str(self.value)
