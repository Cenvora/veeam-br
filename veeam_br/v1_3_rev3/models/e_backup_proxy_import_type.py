from enum import StrEnum


class EBackupProxyImportType(StrEnum):
    VMWARE = "Vmware"

    def __str__(self) -> str:
        return str(self.value)
