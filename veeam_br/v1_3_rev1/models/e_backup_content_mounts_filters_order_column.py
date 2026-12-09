from enum import StrEnum


class EBackupContentMountsFiltersOrderColumn(StrEnum):
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
