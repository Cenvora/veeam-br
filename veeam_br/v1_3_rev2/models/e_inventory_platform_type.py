from enum import StrEnum


class EInventoryPlatformType(StrEnum):
    AGENT = "Agent"
    CLOUDDIRECTOR = "CloudDirector"
    HYPERV = "HyperV"
    NUTANIX = "Nutanix"
    PROXMOX = "Proxmox"
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
