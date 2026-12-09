from enum import StrEnum


class EUnstructuredDataServersFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    NAME = "Name"
    REGION = "Region"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
