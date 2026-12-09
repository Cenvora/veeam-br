from enum import StrEnum


class ELinuxPackageFiltersOrderColumn(StrEnum):
    DISTRIBUTIONNAME = "DistributionName"
    NAME = "Name"

    def __str__(self) -> str:
        return str(self.value)
