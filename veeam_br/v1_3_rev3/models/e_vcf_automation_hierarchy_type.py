from enum import Enum


class EVcfAutomationHierarchyType(str, Enum):
    NETWORKS = "Networks"
    STORAGEPOLICIES = "StoragePolicies"
    TENANCY = "Tenancy"

    def __str__(self) -> str:
        return str(self.value)
