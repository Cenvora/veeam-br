from enum import Enum


class EXenInventoryType(str, Enum):
    POOL = "Pool"
    VIRTUALMACHINE = "VirtualMachine"
    VIRTUALMACHINETAG = "VirtualMachineTag"

    def __str__(self) -> str:
        return str(self.value)
