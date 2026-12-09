from enum import StrEnum


class EADObjectFiltersOrderColumn(StrEnum):
    FULLNAME = "FullName"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
