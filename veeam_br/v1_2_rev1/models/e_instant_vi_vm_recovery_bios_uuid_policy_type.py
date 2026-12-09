from enum import StrEnum


class EInstantViVmRecoveryBiosUuidPolicyType(StrEnum):
    GENERATENEW = "generateNew"
    PRESERVE = "preserve"

    def __str__(self) -> str:
        return str(self.value)
