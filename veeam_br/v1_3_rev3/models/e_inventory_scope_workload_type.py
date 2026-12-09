from enum import StrEnum


class EInventoryScopeWorkloadType(StrEnum):
    ACTIVEDIRECTORYFORESTS = "ActiveDirectoryForests"
    AZURE = "Azure"
    BACKUPS = "Backups"
    COMPUTERS = "Computers"
    ENTRAIDTENANT = "EntraIdTenant"
    HPEVME = "HpeVme"
    HYPERV = "HyperV"
    JOBS = "Jobs"
    KUBEVIRT = "KubeVirt"
    NUTANIX = "Nutanix"
    OBJECTSTORAGE = "ObjectStorage"
    OVIRTKVM = "OVirtKvm"
    PLATFORM9 = "Platform9"
    PROXMOX = "Proxmox"
    REDHATOPENSTACK = "RedHatOpenStack"
    SANGFORHCI = "SangforHci"
    SCALECOMPUTING = "ScaleComputing"
    UNSTRUCTUREDDATA = "UnstructuredData"
    VCFAUTOMATION = "VcfAutomation"
    VERGE = "Verge"
    VIRTUOZZO = "Virtuozzo"
    VSPHERE = "VSphere"
    XEN = "Xen"

    def __str__(self) -> str:
        return str(self.value)
