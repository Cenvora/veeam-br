from enum import StrEnum


class EScaleComputingInventoryType(StrEnum):
    CLUSTER = "Cluster"
    VIRTUALMACHINE = "VirtualMachine"
    VIRTUALMACHINETAG = "VirtualMachineTag"

    def __str__(self) -> str:
        return str(self.value)
