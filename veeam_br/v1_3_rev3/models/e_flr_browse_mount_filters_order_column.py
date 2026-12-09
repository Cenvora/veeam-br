from enum import StrEnum


class EFlrBrowseMountFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"

    def __str__(self) -> str:
        return str(self.value)
