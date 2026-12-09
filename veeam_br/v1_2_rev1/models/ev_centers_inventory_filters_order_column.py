from enum import StrEnum


class EvCentersInventoryFiltersOrderColumn(StrEnum):
    NAME = "Name"
    OBJECTID = "ObjectId"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
