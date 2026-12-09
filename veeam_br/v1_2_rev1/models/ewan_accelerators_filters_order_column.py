from enum import StrEnum


class EWANAcceleratorsFiltersOrderColumn(StrEnum):
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
