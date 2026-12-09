from enum import StrEnum


class EUnixPackageFiltersOrderColumn(StrEnum):
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
