from enum import Enum


class EScaleComputingInventoryType(str, Enum):
    CLUSTER = "Cluster"
    VIRTUALMACHINE = "VirtualMachine"
    VIRTUALMACHINETAG = "VirtualMachineTag"

    def __str__(self) -> str:
        return str(self.value)
