from enum import StrEnum


class EVmwareFcdInstantRecoveryMountsFiltersOrderColumn(StrEnum):
    NAME = "Name"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
