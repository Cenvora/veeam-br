from enum import StrEnum


class EViHostType(StrEnum):
    ESX = "ESX"
    ESXI = "ESXi"
    VC = "VC"

    def __str__(self) -> str:
        return str(self.value)
