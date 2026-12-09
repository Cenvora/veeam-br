from enum import StrEnum


class EntraIdTenantRevealedBitlockerRecoveryKeyModelVolumeType(StrEnum):
    FIXEDDATAVOLUME = "FixedDataVolume"
    OPERATINGSYSTEMVOLUME = "OperatingSystemVolume"
    REMOVABLEDATAVOLUME = "RemovableDataVolume"
    UNKNOWNFUTUREVALUE = "UnknownFutureValue"

    def __str__(self) -> str:
        return str(self.value)
