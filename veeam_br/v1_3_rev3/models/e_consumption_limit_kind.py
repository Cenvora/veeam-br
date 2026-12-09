from enum import StrEnum


class EConsumptionLimitKind(StrEnum):
    PB = "PB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
