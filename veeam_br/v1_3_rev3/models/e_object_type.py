from enum import Enum


class EObjectType(str, Enum):
    DATABASE = "Database"
    DIRECTORY = "Directory"
    MSSQLAVAILABILITYGROUP = "MssqlAvailabilityGroup"
    MSSQLFAILOVERCLUSTER = "MssqlFailoverCluster"
    MSSQLINSTANCE = "MssqlInstance"

    def __str__(self) -> str:
        return str(self.value)
