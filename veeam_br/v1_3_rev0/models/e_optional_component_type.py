from enum import StrEnum


class EOptionalComponentType(StrEnum):
    CATALYSTSDK = "CatalystSdk"
    CIFSGATEWAY = "CifsGateway"
    DDBOOSTSDK = "DDBoostSdk"
    GUESTINTERACTIONPROXY = "GuestInteractionProxy"
    MOUNTTARGET = "MountTarget"
    NFSGATEWAY = "NfsGateway"
    SNAPDIFFV3 = "SnapDiffV3"

    def __str__(self) -> str:
        return str(self.value)
