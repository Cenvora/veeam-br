from enum import StrEnum


class EGuestFSIndexingMode(StrEnum):
    DISABLE = "disable"
    INDEXALL = "indexAll"
    INDEXALLEXCEPT = "indexAllExcept"
    INDEXONLY = "indexOnly"

    def __str__(self) -> str:
        return str(self.value)
