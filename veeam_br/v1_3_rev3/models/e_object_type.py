from enum import StrEnum


class EObjectType(StrEnum):
    DATABASE = "Database"
    DIRECTORY = "Directory"
    MSSQLAVAILABILITYGROUP = "MssqlAvailabilityGroup"
    MSSQLFAILOVERCLUSTER = "MssqlFailoverCluster"
    MSSQLINSTANCE = "MssqlInstance"

    def __str__(self) -> str:
        return str(self.value)
