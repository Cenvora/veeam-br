from enum import StrEnum


class EUserType(StrEnum):
    EXTERNALGROUP = "ExternalGroup"
    EXTERNALUSER = "ExternalUser"
    INTERNALGROUP = "InternalGroup"
    INTERNALUSER = "InternalUser"

    def __str__(self) -> str:
        return str(self.value)
