from enum import Enum


class EStorageProtocol(str, Enum):
    FIBRECHANNEL = "FibreChannel"
    ISCSI = "Iscsi"
    NFS = "Nfs"
    NVME = "NVMe"
    SMB = "Smb"

    def __str__(self) -> str:
        return str(self.value)
