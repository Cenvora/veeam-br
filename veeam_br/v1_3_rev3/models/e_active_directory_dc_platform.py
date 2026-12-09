from enum import StrEnum


class EActiveDirectoryDcPlatform(StrEnum):
    AGENT = "Agent"
    HYPERV = "HyperV"
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
