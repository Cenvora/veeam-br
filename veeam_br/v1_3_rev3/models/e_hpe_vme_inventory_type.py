from enum import StrEnum


class EHpeVmeInventoryType(StrEnum):
    CLUSTER = "Cluster"
    MORPHEUS = "Morpheus"
    TENANT = "Tenant"
    VIRTUALMACHINE = "VirtualMachine"
    VMTAG = "VmTag"

    def __str__(self) -> str:
        return str(self.value)
