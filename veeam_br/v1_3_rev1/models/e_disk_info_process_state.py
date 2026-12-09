from enum import StrEnum


class EDiskInfoProcessState(StrEnum):
    INPROCESSING = "InProcessing"
    NOTPROCESSED = "NotProcessed"
    PARTIALLYPROCESSED = "PartiallyProcessed"
    PROCESSED = "Processed"

    def __str__(self) -> str:
        return str(self.value)
