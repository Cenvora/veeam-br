from enum import Enum


class EUniversalCdpDestinationType(str, Enum):
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
