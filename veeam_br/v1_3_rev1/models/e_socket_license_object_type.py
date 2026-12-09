from enum import StrEnum


class ESocketLicenseObjectType(StrEnum):
    HYPERV = "HyperV"
    UNIVERSAL = "Universal"
    UNLICENSED = "Unlicensed"
    VSPHERE = "vSphere"

    def __str__(self) -> str:
        return str(self.value)
