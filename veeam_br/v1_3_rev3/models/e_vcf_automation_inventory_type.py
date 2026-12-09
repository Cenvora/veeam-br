from enum import Enum


class EVcfAutomationInventoryType(str, Enum):
    DATASTORE = "Datastore"
    NAMESPACE = "Namespace"
    ORGANIZATION = "Organization"
    PROJECT = "Project"
    STORAGEPOLICY = "StoragePolicy"
    SUBNET = "Subnet"
    SUBNETSET = "SubnetSet"
    UNKNOWN = "Unknown"
    VCFAUTOMATIONSERVER = "VcfAutomationServer"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
