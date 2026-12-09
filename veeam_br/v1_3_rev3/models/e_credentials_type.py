from enum import StrEnum


class ECredentialsType(StrEnum):
    KUBEVIRT = "KubeVirt"
    LINUX = "Linux"
    MANAGEDSERVICE = "ManagedService"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
