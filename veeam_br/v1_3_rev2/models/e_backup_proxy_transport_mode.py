from enum import StrEnum


class EBackupProxyTransportMode(StrEnum):
    AUTO = "Auto"
    DIRECTACCESS = "DirectAccess"
    NETWORK = "Network"
    VIRTUALAPPLIANCE = "VirtualAppliance"

    def __str__(self) -> str:
        return str(self.value)
