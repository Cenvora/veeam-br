from enum import StrEnum


class EExternalRepositoryOwnerType(StrEnum):
    VAL = "VAL"
    VAW = "VAW"
    VBR = "VBR"
    VMB = "VMB"

    def __str__(self) -> str:
        return str(self.value)
