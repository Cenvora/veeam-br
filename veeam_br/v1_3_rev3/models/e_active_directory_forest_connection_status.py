from enum import Enum


class EActiveDirectoryForestConnectionStatus(str, Enum):
    CONNECTED = "Connected"
    DISCONNECTED = "Disconnected"

    def __str__(self) -> str:
        return str(self.value)
