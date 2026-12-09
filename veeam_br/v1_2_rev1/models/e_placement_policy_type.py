from enum import StrEnum


class EPlacementPolicyType(StrEnum):
    DATALOCALITY = "DataLocality"
    PERFORMANCE = "Performance"

    def __str__(self) -> str:
        return str(self.value)
