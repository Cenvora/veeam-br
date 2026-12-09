from enum import StrEnum


class EHypeVProxyType(StrEnum):
    OFFHOST = "offHost"
    ONHOST = "onHost"

    def __str__(self) -> str:
        return str(self.value)
