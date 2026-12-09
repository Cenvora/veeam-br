from enum import Enum


class ECdpIoFilterAction(str, Enum):
    CLAIMOWNERSHIP = "ClaimOwnership"
    INSTALL = "Install"
    UNINSTALL = "Uninstall"

    def __str__(self) -> str:
        return str(self.value)
