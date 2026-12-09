from enum import StrEnum


class EInstantUnstructuredDataRecoveryMountsFiltersOrderColumn(StrEnum):
    NAME = "Name"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
