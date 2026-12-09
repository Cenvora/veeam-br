from enum import Enum


class EActiveDirectoryDcPlatform(str, Enum):
    AGENT = "Agent"
    HYPERV = "HyperV"
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
