from enum import StrEnum


class EManagedServerType(StrEnum):
    CLOUDDIRECTORHOST = "CloudDirectorHost"
    HPEVMECLUSTER = "HpeVmeCluster"
    HPEVMEMANAGER = "HpeVmeManager"
    HVCLUSTER = "HvCluster"
    HVSERVER = "HvServer"
    KUBEVIRTCLUSTER = "KubeVirtCluster"
    LINUXHOST = "LinuxHost"
    NUTANIXCLUSTER = "NutanixCluster"
    OPENNEBULAMANAGER = "OpenNebulaManager"
    OVIRTKVMMANAGER = "OVirtKvmManager"
    PLATFORM9MANAGER = "Platform9Manager"
    PRISMCENTRAL = "PrismCentral"
    PROXMOXCLUSTER = "ProxmoxCluster"
    PROXMOXNODE = "ProxmoxNode"
    REDHATOPENSTACKSERVER = "RedHatOpenStackServer"
    SANGFORHCICLUSTER = "SangforHciCluster"
    SANGFORHCIMANAGER = "SangforHciManager"
    SCALECOMPUTINGCLUSTER = "ScaleComputingCluster"
    SCVMM = "SCVMM"
    SMBV3CLUSTER = "SmbV3Cluster"
    SMBV3STANDALONEHOST = "SmbV3StandaloneHost"
    VBFORAWS = "VbForAws"
    VBFORAZURE = "VbForAzure"
    VBFORGCP = "VbForGcp"
    VCFAUTOMATION = "VcfAutomation"
    VERGEIOMANAGER = "VergeIoManager"
    VIHOST = "ViHost"
    VIRTUOZZOSERVER = "VirtuozzoServer"
    WINDOWSHOST = "WindowsHost"
    XCPNGPOOL = "XcpNgPool"
    XENSERVERPOOL = "XenServerPool"

    def __str__(self) -> str:
        return str(self.value)
