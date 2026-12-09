from enum import StrEnum


class EXenInventoryType(StrEnum):
    POOL = "Pool"
    VIRTUALMACHINE = "VirtualMachine"
    VIRTUALMACHINETAG = "VirtualMachineTag"

    def __str__(self) -> str:
        return str(self.value)
