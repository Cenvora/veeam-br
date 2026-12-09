from enum import StrEnum


class EExternalRepositoriesFiltersOrderColumn(StrEnum):
    NAME = "Name"
    PATH = "Path"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
