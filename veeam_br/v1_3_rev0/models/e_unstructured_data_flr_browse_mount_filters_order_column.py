from enum import StrEnum


class EUnstructuredDataFlrBrowseMountFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"

    def __str__(self) -> str:
        return str(self.value)
