from enum import Enum


class EKubeVirtInventoryType(str, Enum):
    CLUSTER = "Cluster"
    LABEL = "Label"
    NAMESPACE = "Namespace"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
