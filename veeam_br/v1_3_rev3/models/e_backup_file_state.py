from enum import StrEnum


class EBackupFileState(StrEnum):
    INACCESSIBLE = "Inaccessible"
    OK = "Ok"
    PROCESSING = "Processing"

    def __str__(self) -> str:
        return str(self.value)
