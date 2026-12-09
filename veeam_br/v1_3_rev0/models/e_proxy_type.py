from enum import StrEnum


class EProxyType(StrEnum):
    GENERALPURPOSEPROXY = "GeneralPurposeProxy"
    HVPROXY = "HvProxy"
    VIPROXY = "ViProxy"

    def __str__(self) -> str:
        return str(self.value)
