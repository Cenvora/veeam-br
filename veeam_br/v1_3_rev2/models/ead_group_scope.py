from enum import StrEnum


class EADGroupScope(StrEnum):
    DOMAINLOCAL = "DomainLocal"
    GLOBAL = "Global"
    UNIVERSAL = "Universal"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
