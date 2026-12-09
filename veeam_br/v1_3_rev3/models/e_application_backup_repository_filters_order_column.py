from enum import StrEnum


class EApplicationBackupRepositoryFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
