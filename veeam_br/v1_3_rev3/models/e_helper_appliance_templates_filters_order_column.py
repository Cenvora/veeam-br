from enum import StrEnum


class EHelperApplianceTemplatesFiltersOrderColumn(StrEnum):
    LOCATION = "Location"
    RESOURCEGROUP = "ResourceGroup"

    def __str__(self) -> str:
        return str(self.value)
