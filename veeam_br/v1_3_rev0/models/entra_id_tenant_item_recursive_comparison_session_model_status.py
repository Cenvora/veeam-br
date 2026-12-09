from enum import StrEnum


class EntraIdTenantItemRecursiveComparisonSessionModelStatus(StrEnum):
    FAILURE = "Failure"
    RUNNING = "Running"
    SUCCESS = "Success"

    def __str__(self) -> str:
        return str(self.value)
