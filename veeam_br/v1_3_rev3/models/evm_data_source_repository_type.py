from enum import StrEnum


class EVMDataSourceRepositoryType(StrEnum):
    BACKUPFILES = "BackupFiles"
    PRODUCTIONSTORAGE = "ProductionStorage"

    def __str__(self) -> str:
        return str(self.value)
