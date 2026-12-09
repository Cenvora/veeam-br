from enum import StrEnum


class EStorageProtocol(StrEnum):
    FIBRECHANNEL = "FibreChannel"
    ISCSI = "Iscsi"
    NFS = "Nfs"
    NVME = "NVMe"
    SMB = "Smb"

    def __str__(self) -> str:
        return str(self.value)
