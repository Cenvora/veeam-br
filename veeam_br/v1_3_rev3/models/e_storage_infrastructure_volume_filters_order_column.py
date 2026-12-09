from enum import Enum


class EStorageInfrastructureVolumeFiltersOrderColumn(str, Enum):
    HOSTNAME = "HostName"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
