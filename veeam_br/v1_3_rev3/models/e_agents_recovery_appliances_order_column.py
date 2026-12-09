from enum import StrEnum


class EAgentsRecoveryAppliancesOrderColumn(StrEnum):
    ADDRESSES = "Addresses"
    CREATIONTIME = "CreationTime"
    HOSTNAME = "HostName"
    ISDETACHED = "IsDetached"
    LASTCONTACTTIME = "LastContactTime"
    PLATFORMTYPE = "PlatformType"
    VERSION = "Version"

    def __str__(self) -> str:
        return str(self.value)
