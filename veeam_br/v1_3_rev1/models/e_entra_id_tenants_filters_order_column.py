from enum import StrEnum


class EEntraIDTenantsFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
