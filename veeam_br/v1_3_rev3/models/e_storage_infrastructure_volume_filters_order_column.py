from enum import StrEnum


class EStorageInfrastructureVolumeFiltersOrderColumn(StrEnum):
    HOSTNAME = "HostName"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
