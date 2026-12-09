from enum import StrEnum


class EPlatformType(StrEnum):
    CLOUDDIRECTOR = "CloudDirector"
    CUSTOMPLATFORM = "CustomPlatform"
    ENTRAID = "EntraID"
    HYPERV = "HyperV"
    LINUXPHYSICAL = "LinuxPhysical"
    TAPE = "Tape"
    TEST = "Test"
    UNSTRUCTUREDDATA = "UnstructuredData"
    VMWARE = "VMware"
    WINDOWSPHYSICAL = "WindowsPhysical"

    def __str__(self) -> str:
        return str(self.value)
