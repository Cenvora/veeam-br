from enum import StrEnum


class EVcfAutomationHierarchyType(StrEnum):
    NETWORKS = "Networks"
    STORAGEPOLICIES = "StoragePolicies"
    TENANCY = "Tenancy"

    def __str__(self) -> str:
        return str(self.value)
