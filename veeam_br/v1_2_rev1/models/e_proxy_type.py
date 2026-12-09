from enum import StrEnum


class EProxyType(StrEnum):
    VIPROXY = "ViProxy"

    def __str__(self) -> str:
        return str(self.value)
