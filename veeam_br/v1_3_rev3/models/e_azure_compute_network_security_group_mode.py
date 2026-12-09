from enum import StrEnum


class EAzureComputeNetworkSecurityGroupMode(StrEnum):
    CREATENEW = "CreateNew"
    DONOTASSIGN = "DoNotAssign"
    EXISTING = "Existing"

    def __str__(self) -> str:
        return str(self.value)
