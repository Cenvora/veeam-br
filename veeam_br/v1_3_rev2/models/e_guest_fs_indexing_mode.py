from enum import StrEnum


class EGuestFSIndexingMode(StrEnum):
    DISABLE = "Disable"
    INDEXALL = "IndexAll"
    INDEXALLEXCEPT = "IndexAllExcept"
    INDEXONLY = "IndexOnly"

    def __str__(self) -> str:
        return str(self.value)
