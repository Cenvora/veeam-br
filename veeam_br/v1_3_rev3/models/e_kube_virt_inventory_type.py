from enum import StrEnum


class EKubeVirtInventoryType(StrEnum):
    CLUSTER = "Cluster"
    LABEL = "Label"
    NAMESPACE = "Namespace"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
