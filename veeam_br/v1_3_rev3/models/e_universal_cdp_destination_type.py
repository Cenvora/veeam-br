from enum import StrEnum


class EUniversalCdpDestinationType(StrEnum):
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
