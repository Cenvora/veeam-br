from enum import StrEnum


class ENutanixInventoryType(StrEnum):
    CATEGORY = "Category"
    CLUSTER = "Cluster"
    PRISMCENTRAL = "PrismCentral"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
