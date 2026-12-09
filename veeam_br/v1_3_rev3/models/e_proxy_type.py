from enum import StrEnum


class EProxyType(StrEnum):
    CDPPROXY = "CdpProxy"
    GENERALPURPOSEPROXY = "GeneralPurposeProxy"
    HPEVME = "HpeVme"
    HVPROXY = "HvProxy"
    NUTANIXAHV = "NutanixAHV"
    OPENNEBULA = "OpenNebula"
    OVIRTKVM = "OVirtKvm"
    PLATFORM9 = "Platform9"
    PVE = "PVE"
    REDHATOPENSTACK = "RedHatOpenStack"
    SANGFORHCI = "SangforHci"
    SCALECOMPUTING = "ScaleComputing"
    VERGEIO = "VergeIo"
    VIPROXY = "ViProxy"
    VIRTUOZZO = "Virtuozzo"
    XEN = "Xen"

    def __str__(self) -> str:
        return str(self.value)
