from enum import StrEnum


class EGlobalVMExclusionsFiltersOrderColumn(StrEnum):
    NAME = "Name"
    NOTE = "Note"

    def __str__(self) -> str:
        return str(self.value)
