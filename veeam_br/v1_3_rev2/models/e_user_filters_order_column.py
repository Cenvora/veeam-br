from enum import StrEnum


class EUserFiltersOrderColumn(StrEnum):
    ISSERVICEACCOUNT = "IsServiceAccount"
    MFAENABLED = "MfaEnabled"
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
