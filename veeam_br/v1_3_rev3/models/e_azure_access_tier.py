from enum import StrEnum


class EAzureAccessTier(StrEnum):
    COOL = "Cool"
    HOT = "Hot"

    def __str__(self) -> str:
        return str(self.value)
