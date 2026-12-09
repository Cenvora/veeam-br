from enum import StrEnum


class EBackupContentMountsFiltersOrderColumn(StrEnum):
    STATE = "state"

    def __str__(self) -> str:
        return str(self.value)
