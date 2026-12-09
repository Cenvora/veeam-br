from enum import StrEnum


class EInventoryPlatformType(StrEnum):
    AGENT = "Agent"
    CLOUDDIRECTOR = "CloudDirector"
    HPEVME = "HpeVme"
    HYPERV = "HyperV"
    KUBEVIRT = "KubeVirt"
    NUTANIX = "Nutanix"
    OVIRTKVM = "OVirtKvm"
    PLATFORM9 = "Platform9"
    PROXMOX = "Proxmox"
    REDHATOPENSTACK = "RedHatOpenStack"
    SANGFORHCI = "SangforHci"
    SCALECOMPUTING = "ScaleComputing"
    VCFAUTOMATION = "VcfAutomation"
    VERGE = "Verge"
    VIRTUOZZO = "Virtuozzo"
    VSPHERE = "VSphere"
    XEN = "Xen"

    def __str__(self) -> str:
        return str(self.value)
