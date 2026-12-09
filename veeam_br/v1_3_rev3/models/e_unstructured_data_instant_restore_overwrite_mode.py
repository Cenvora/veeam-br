from enum import StrEnum


class EUnstructuredDataInstantRestoreOverwriteMode(StrEnum):
    OVERWRITE = "Overwrite"
    REPLACEOLDER = "ReplaceOlder"

    def __str__(self) -> str:
        return str(self.value)
