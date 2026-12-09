from enum import StrEnum


class EInstantVMRecoveryModeType(StrEnum):
    CUSTOMIZED = "Customized"
    ORIGINALLOCATION = "OriginalLocation"
    OTHERPLATFORM = "OtherPlatform"

    def __str__(self) -> str:
        return str(self.value)
