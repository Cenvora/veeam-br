from enum import StrEnum


class EBackupOptionsFiltersOrderColumn(StrEnum):
    CODE = "Code"
    DESCRIPTION = "Description"
    GROUP = "Group"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
