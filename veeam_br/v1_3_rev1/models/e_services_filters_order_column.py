from enum import StrEnum


class EServicesFiltersOrderColumn(StrEnum):
    NAME = "Name"
    PORT = "Port"

    def __str__(self) -> str:
        return str(self.value)
