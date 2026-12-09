from enum import StrEnum


class EProxmoxInventoryType(StrEnum):
    CLUSTER = "Cluster"
    NODE = "Node"
    POOL = "Pool"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
