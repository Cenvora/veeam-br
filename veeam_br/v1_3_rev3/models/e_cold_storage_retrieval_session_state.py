from enum import StrEnum


class EColdStorageRetrievalSessionState(StrEnum):
    CLEANEDUP = "CleanedUp"
    FAILED = "Failed"
    INITIALIZED = "Initialized"
    ITEMSEARCHCOMPLETE = "ItemSearchComplete"
    RETRIEVED = "Retrieved"

    def __str__(self) -> str:
        return str(self.value)
