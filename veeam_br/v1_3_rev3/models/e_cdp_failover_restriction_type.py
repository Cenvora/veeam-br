from enum import StrEnum


class ECdpFailoverRestrictionType(StrEnum):
    RESTRICTED = "Restricted"
    UNRESTRICTED = "Unrestricted"

    def __str__(self) -> str:
        return str(self.value)
