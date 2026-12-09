from enum import StrEnum


class EStorageOptimization(StrEnum):
    VALUE_0 = "256KB"
    VALUE_1 = "512KB"
    VALUE_2 = "1MB"
    VALUE_3 = "4MB"
    VALUE_4 = "8MB"

    def __str__(self) -> str:
        return str(self.value)
