from enum import StrEnum


class EViRootFiltersOrderColumn(StrEnum):
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
