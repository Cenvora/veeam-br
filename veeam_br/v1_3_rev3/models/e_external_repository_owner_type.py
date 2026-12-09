from enum import Enum


class EExternalRepositoryOwnerType(str, Enum):
    VAL = "VAL"
    VAW = "VAW"
    VBR = "VBR"
    VMB = "VMB"

    def __str__(self) -> str:
        return str(self.value)
