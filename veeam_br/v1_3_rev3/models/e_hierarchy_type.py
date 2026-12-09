from enum import StrEnum


class EHierarchyType(StrEnum):
    DATASTORESANDVMS = "DatastoresAndVms"
    HOSTSANDCLUSTERS = "HostsAndClusters"
    HOSTSANDDATASTORES = "HostsAndDatastores"
    HOSTSANDDISKS = "HostsAndDisks"
    NETWORK = "Network"
    NETWORKSWITCHES = "NetworkSwitches"
    VMSANDTAGS = "VmsAndTags"
    VMSANDTEMPLATES = "VmsAndTemplates"
    VMWAREDATASTORES = "VmwareDatastores"

    def __str__(self) -> str:
        return str(self.value)
