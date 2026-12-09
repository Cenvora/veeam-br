from enum import StrEnum


class ECloudDirectorHierarchyType(StrEnum):
    DATASTORES = "Datastores"
    NETWORK = "Network"
    STORAGEPOLICIES = "StoragePolicies"
    VAPPSANDVMS = "VAppsAndVms"

    def __str__(self) -> str:
        return str(self.value)
