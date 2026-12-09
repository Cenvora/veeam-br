from enum import StrEnum


class ESmbV3HostType(StrEnum):
    SMBV3CLUSTER = "SmbV3Cluster"
    SMBV3STANDALONEHOST = "SmbV3StandaloneHost"

    def __str__(self) -> str:
        return str(self.value)
