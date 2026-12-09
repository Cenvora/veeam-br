from enum import StrEnum


class ESangforHciInventoryType(StrEnum):
    CLUSTER = "Cluster"
    SANGFORCLOUDPLATFORM = "SangforCloudPlatform"
    VIRTUALMACHINE = "VirtualMachine"
    VMGROUP = "VmGroup"
    VMTAG = "VmTag"

    def __str__(self) -> str:
        return str(self.value)
