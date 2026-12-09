from enum import StrEnum


class EUnstructuredDataRestoreOverwriteMode(StrEnum):
    OVERWRITE = "Overwrite"
    REPLACENEWER = "ReplaceNewer"
    REPLACEOLDER = "ReplaceOlder"
    SKIP = "Skip"

    def __str__(self) -> str:
        return str(self.value)
