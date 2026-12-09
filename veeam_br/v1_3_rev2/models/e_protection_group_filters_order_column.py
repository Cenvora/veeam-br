from enum import StrEnum


class EProtectionGroupFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
