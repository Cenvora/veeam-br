from enum import StrEnum


class EFlrBrowseOrderType(StrEnum):
    CREATIONDATE = "CreationDate"
    ITEMSTATE = "ItemState"
    MODIFIEDDATE = "ModifiedDate"
    NAME = "Name"
    SIZE = "Size"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
