from enum import StrEnum


class ECloudMachinesType(StrEnum):
    AMAZON = "Amazon"
    AZURE = "Azure"

    def __str__(self) -> str:
        return str(self.value)
