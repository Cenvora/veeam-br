from enum import Enum


class EBackupFileState(str, Enum):
    INACCESSIBLE = "Inaccessible"
    OK = "Ok"
    PROCESSING = "Processing"

    def __str__(self) -> str:
        return str(self.value)
