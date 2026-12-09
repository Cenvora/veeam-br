from enum import StrEnum


class ECloudDirectorInventoryType(StrEnum):
    CLOUDDIRECTORSERVER = "CloudDirectorServer"
    DATASTORE = "Datastore"
    NETWORK = "Network"
    ORGANIZATION = "Organization"
    ORGANIZATIONVDC = "OrganizationVDC"
    STORAGEPOLICY = "StoragePolicy"
    UNKNOWN = "Unknown"
    VAPP = "vApp"
    VCENTER = "vCenter"
    VIRTUALMACHINE = "VirtualMachine"
    VMTEMPLATE = "VmTemplate"

    def __str__(self) -> str:
        return str(self.value)
