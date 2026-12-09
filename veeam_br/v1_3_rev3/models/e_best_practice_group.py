from enum import Enum


class EBestPracticeGroup(str, Enum):
    GENERAL = "General"
    PRODUCT = "Product"

    def __str__(self) -> str:
        return str(self.value)
