from enum import StrEnum


class EPluggableDatabasesProcessingMode(StrEnum):
    ALL = "All"
    ALLEXCEPTSELECTED = "AllExceptSelected"
    SELECTEDONLY = "SelectedOnly"

    def __str__(self) -> str:
        return str(self.value)
