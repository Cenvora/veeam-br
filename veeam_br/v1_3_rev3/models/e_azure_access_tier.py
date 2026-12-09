from enum import Enum


class EAzureAccessTier(str, Enum):
    COOL = "Cool"
    HOT = "Hot"

    def __str__(self) -> str:
        return str(self.value)
