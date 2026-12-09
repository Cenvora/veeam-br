from enum import StrEnum


class EFailoverPlansFiltersOrderColumn(StrEnum):
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
