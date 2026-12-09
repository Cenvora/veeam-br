from enum import Enum


class EAgentInventoryObjectType(str, Enum):
    CONTAINER = "Container"
    CUSTOM = "Custom"
    DOMAIN = "Domain"
    GROUP = "Group"
    IBMAIXCOMPUTER = "IbmAixComputer"
    LINUXCOMPUTER = "LinuxComputer"
    LINUXPPCCOMPUTER = "LinuxPpcComputer"
    MACCOMPUTER = "MacComputer"
    ORGANIZATIONUNIT = "OrganizationUnit"
    PROTECTIONGROUP = "ProtectionGroup"
    SOLARISINTELCOMPUTER = "SolarisIntelComputer"
    SOLARISSPARCCOMPUTER = "SolarisSparcComputer"
    UNIXCOMPUTER = "UnixComputer"
    WINDOWSCLUSTER = "WindowsCluster"
    WINDOWSCOMPUTER = "WindowsComputer"

    def __str__(self) -> str:
        return str(self.value)
