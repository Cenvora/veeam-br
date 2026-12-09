from enum import StrEnum


class ECdpIoFilterAction(StrEnum):
    CLAIMOWNERSHIP = "ClaimOwnership"
    INSTALL = "Install"
    UNINSTALL = "Uninstall"

    def __str__(self) -> str:
        return str(self.value)
