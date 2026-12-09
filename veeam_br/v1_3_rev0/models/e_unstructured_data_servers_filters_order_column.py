from enum import StrEnum


class EUnstructuredDataServersFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
