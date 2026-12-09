from enum import StrEnum


class EFailoverPlanType(StrEnum):
    VMWARE = "Vmware"

    def __str__(self) -> str:
        return str(self.value)
