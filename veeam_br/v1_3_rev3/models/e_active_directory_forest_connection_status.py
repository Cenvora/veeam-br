from enum import StrEnum


class EActiveDirectoryForestConnectionStatus(StrEnum):
    CONNECTED = "Connected"
    DISCONNECTED = "Disconnected"

    def __str__(self) -> str:
        return str(self.value)
