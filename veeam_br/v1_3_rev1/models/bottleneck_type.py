from enum import StrEnum


class BottleneckType(StrEnum):
    CPU = "Cpu"
    CPUBACKUP = "CpuBackup"
    HUGETENANT = "HugeTenant"
    NOISSUES = "NoIssues"
    RAM = "Ram"

    def __str__(self) -> str:
        return str(self.value)
