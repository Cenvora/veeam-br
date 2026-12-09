from enum import StrEnum


class EBackupProxyTransportMode(StrEnum):
    AUTO = "auto"
    DIRECTACCESS = "directAccess"
    NETWORK = "network"
    VIRTUALAPPLIANCE = "virtualAppliance"

    def __str__(self) -> str:
        return str(self.value)
