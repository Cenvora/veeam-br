from enum import StrEnum


class EEmbeddedRecoveryMediaState(StrEnum):
    CREATED = "Created"
    FAILED = "Failed"
    NOTCREATED = "NotCreated"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
