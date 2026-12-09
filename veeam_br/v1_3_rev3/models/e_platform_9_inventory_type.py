from enum import StrEnum


class EPlatform9InventoryType(StrEnum):
    CLUSTER = "Cluster"
    DATACENTER = "DataCenter"
    SUBCLUSTER = "SubCluster"
    VIRTUALMACHINE = "VirtualMachine"
    VMTAG = "VmTag"

    def __str__(self) -> str:
        return str(self.value)
