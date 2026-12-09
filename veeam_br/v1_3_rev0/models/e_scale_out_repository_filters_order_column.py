from enum import StrEnum


class EScaleOutRepositoryFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    ENCRYPTIONSTATE = "EncryptionState"
    HOST = "Host"
    NAME = "Name"
    PATH = "Path"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
