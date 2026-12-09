from enum import StrEnum


class ESpeedUnit(StrEnum):
    KBYTEPERSEC = "KbytePerSec"
    MBITPERSPEC = "MbitPerSpec"
    MBYTEPERSEC = "MbytePerSec"

    def __str__(self) -> str:
        return str(self.value)
