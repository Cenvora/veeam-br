from enum import StrEnum


class EInstantViVmRecoveryBiosUuidPolicyType(StrEnum):
    GENERATENEW = "GenerateNew"
    PRESERVE = "Preserve"

    def __str__(self) -> str:
        return str(self.value)
