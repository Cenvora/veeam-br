from enum import StrEnum


class ETaskType(StrEnum):
    COMMON = "Common"
    DEPLOYMENTKIT = "DeploymentKit"
    FLRDOWNLOAD = "FlrDownload"
    FLRRESTORE = "FlrRestore"
    FLRSEARCH = "FlrSearch"
    HIERARCHYRESCAN = "HierarchyRescan"
    JOBSOURCESSIZECALCULATION = "JobSourcesSizeCalculation"
    PROTECTIONGROUPPACKAGES = "ProtectionGroupPackages"
    RECOVERYMEDIA = "RecoveryMedia"

    def __str__(self) -> str:
        return str(self.value)
