from enum import StrEnum


class EEncryptionPasswordsFiltersOrderColumn(StrEnum):
    HINT = "Hint"
    MODIFICATIONTIME = "ModificationTime"

    def __str__(self) -> str:
        return str(self.value)
