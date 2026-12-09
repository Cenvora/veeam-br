from enum import StrEnum


class EAgentDiscoveredEntityStatus(StrEnum):
    OFFLINE = "Offline"
    ONLINE = "Online"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
