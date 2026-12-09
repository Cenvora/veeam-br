from enum import StrEnum


class EUserFiltersOrderColumn(StrEnum):
    ISSERVICEACCOUNT = "IsServiceAccount"
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
