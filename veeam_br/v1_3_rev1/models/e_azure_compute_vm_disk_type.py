from enum import StrEnum


class EAzureComputeVMDiskType(StrEnum):
    PREMIUMSSD = "PremiumSSD"
    STANDARDHDD = "StandardHDD"
    STANDARDSSD = "StandardSSD"

    def __str__(self) -> str:
        return str(self.value)
