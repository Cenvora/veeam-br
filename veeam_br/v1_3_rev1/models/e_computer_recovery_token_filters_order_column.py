from enum import StrEnum


class EComputerRecoveryTokenFiltersOrderColumn(StrEnum):
    EXPIRATIONDATE = "ExpirationDate"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
