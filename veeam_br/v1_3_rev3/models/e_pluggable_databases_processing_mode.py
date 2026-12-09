from enum import Enum


class EPluggableDatabasesProcessingMode(str, Enum):
    ALL = "All"
    ALLEXCEPTSELECTED = "AllExceptSelected"
    SELECTEDONLY = "SelectedOnly"

    def __str__(self) -> str:
        return str(self.value)
