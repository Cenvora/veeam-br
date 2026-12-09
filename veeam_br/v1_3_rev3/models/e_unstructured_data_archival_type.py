from enum import StrEnum


class EUnstructuredDataArchivalType(StrEnum):
    ALL = "All"
    EXCLUSIONMASK = "ExclusionMask"
    INCLUSIONMASK = "InclusionMask"

    def __str__(self) -> str:
        return str(self.value)
