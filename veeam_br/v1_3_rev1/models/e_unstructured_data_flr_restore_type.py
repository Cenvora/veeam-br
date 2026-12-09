from enum import StrEnum


class EUnstructuredDataFLRRestoreType(StrEnum):
    CHANGEDONLY = "ChangedOnly"
    KEEP = "Keep"
    OVERWRITE = "Overwrite"

    def __str__(self) -> str:
        return str(self.value)
