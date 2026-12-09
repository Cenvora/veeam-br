from enum import StrEnum


class ERestoreOptionsFiltersOrderColumn(StrEnum):
    CODE = "Code"
    DESCRIPTION = "Description"
    GROUP = "Group"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
