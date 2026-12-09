from enum import StrEnum


class EVmwareFcdInstantRecoveryMountsFiltersOrderColumn(StrEnum):
    NAME = "name"
    STATE = "state"

    def __str__(self) -> str:
        return str(self.value)
