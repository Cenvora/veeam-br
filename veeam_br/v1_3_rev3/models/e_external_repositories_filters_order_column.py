from enum import Enum


class EExternalRepositoriesFiltersOrderColumn(str, Enum):
    NAME = "Name"
    PATH = "Path"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
