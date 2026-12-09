from enum import Enum


class EPlatform9InventoryType(str, Enum):
    CLUSTER = "Cluster"
    DATACENTER = "DataCenter"
    SUBCLUSTER = "SubCluster"
    VIRTUALMACHINE = "VirtualMachine"
    VMTAG = "VmTag"

    def __str__(self) -> str:
        return str(self.value)
