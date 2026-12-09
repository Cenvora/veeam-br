from enum import StrEnum


class ECloudMachinesObjectType(StrEnum):
    MACHINE = "Machine"
    REGION = "Region"
    TAG = "Tag"

    def __str__(self) -> str:
        return str(self.value)
