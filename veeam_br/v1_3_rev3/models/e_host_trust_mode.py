from enum import StrEnum


class EHostTrustMode(StrEnum):
    TRUSTALL = "TrustAll"
    TRUSTSPECIFIED = "TrustSpecified"

    def __str__(self) -> str:
        return str(self.value)
