from enum import StrEnum


class EBackupEncryptionState(StrEnum):
    DECRYPTED = "Decrypted"
    ENCRYPTED = "Encrypted"
    UNENCRYPTED = "Unencrypted"

    def __str__(self) -> str:
        return str(self.value)
