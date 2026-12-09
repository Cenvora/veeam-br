from enum import StrEnum


class EUnstructuredDataInventoryBrowseOrderType(StrEnum):
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
