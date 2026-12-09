from enum import StrEnum


class EFlrPlatformType(StrEnum):
    AGENT = "Agent"
    CLOUDDIRECTOR = "CloudDirector"
    HYPERV = "HyperV"
    VMWARE = "VMware"

    def __str__(self) -> str:
        return str(self.value)
