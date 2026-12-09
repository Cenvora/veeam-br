from enum import StrEnum


class EntraIdTenantItemComparisonSessionModelStatus(StrEnum):
    FAILURE = "Failure"
    RUNNING = "Running"
    SUCCESS = "Success"

    def __str__(self) -> str:
        return str(self.value)
