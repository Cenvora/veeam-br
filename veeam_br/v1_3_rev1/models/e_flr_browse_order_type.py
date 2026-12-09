from enum import StrEnum


class EFlrBrowseOrderType(StrEnum):
    CREATIONDATE = "CreationDate"
    ITEMSTATE = "ItemState"
    LOCATION = "Location"
    MODIFIEDDATE = "ModifiedDate"
    NAME = "Name"
    OWNER = "Owner"
    SIZE = "Size"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
