from enum import Enum


class EKubeVirtCredentialsTypeName(str, Enum):
    KBVPROXYTOKEN = "KbvProxyToken"

    def __str__(self) -> str:
        return str(self.value)
