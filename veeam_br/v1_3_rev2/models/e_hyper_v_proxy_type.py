from enum import StrEnum


class EHyperVProxyType(StrEnum):
    OFFHOST = "OffHost"
    ONHOST = "OnHost"

    def __str__(self) -> str:
        return str(self.value)
