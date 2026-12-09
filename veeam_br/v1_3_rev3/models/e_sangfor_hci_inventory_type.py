from enum import Enum


class ESangforHciInventoryType(str, Enum):
    CLUSTER = "Cluster"
    SANGFORCLOUDPLATFORM = "SangforCloudPlatform"
    VIRTUALMACHINE = "VirtualMachine"
    VMGROUP = "VmGroup"
    VMTAG = "VmTag"

    def __str__(self) -> str:
        return str(self.value)
