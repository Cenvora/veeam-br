from enum import StrEnum


class EBackupProxyImportType(StrEnum):
    VMWARE = "vmware"

    def __str__(self) -> str:
        return str(self.value)
