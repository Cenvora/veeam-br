from enum import StrEnum


class ExportLogsScopeType(StrEnum):
    HOSTS = "Hosts"
    JOBS = "Jobs"

    def __str__(self) -> str:
        return str(self.value)
