from enum import StrEnum


class EWANAcceleratorCacheSizeUnit(StrEnum):
    B = "B"
    GB = "GB"
    KB = "KB"
    MB = "MB"
    PB = "PB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
