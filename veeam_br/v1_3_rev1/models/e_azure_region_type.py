from enum import StrEnum


class EAzureRegionType(StrEnum):
    CHINA = "China"
    GLOBAL = "Global"
    GOVERNMENT = "Government"

    def __str__(self) -> str:
        return str(self.value)
