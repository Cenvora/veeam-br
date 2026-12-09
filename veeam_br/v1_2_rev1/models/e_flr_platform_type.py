from enum import StrEnum


class EFlrPlatformType(StrEnum):
    AGENT = "Agent"
    HYPERV = "HyperV"
    VMWARE = "VMware"

    def __str__(self) -> str:
        return str(self.value)
