from enum import StrEnum


class EKubeVirtCredentialsTypeName(StrEnum):
    KBVPROXYTOKEN = "KbvProxyToken"

    def __str__(self) -> str:
        return str(self.value)
