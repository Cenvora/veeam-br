from enum import StrEnum


class EBackupModeType(StrEnum):
    FULL = "Full"
    INCREMENTAL = "Incremental"
    REVERSEINCREMENTAL = "ReverseIncremental"
    TRANSFORM = "Transform"
    TRANSFORMFOREVERINCREMENTAL = "TransformForeverIncremental"

    def __str__(self) -> str:
        return str(self.value)
