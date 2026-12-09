from enum import StrEnum


class EKMSFiltersOrderColumn(StrEnum):
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
