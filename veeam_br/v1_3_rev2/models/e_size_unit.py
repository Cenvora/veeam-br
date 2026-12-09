from enum import StrEnum


class ESizeUnit(StrEnum):
    BYTE = "Byte"
    GB = "Gb"
    KB = "Kb"
    MB = "Mb"

    def __str__(self) -> str:
        return str(self.value)
