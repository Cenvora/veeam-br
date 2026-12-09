from enum import StrEnum


class EEncryptionType(StrEnum):
    BYKMS = "ByKms"
    BYUSERPASSWORD = "ByUserPassword"

    def __str__(self) -> str:
        return str(self.value)
