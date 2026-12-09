from enum import StrEnum


class EBestPracticeGroup(StrEnum):
    GENERAL = "General"
    PRODUCT = "Product"

    def __str__(self) -> str:
        return str(self.value)
