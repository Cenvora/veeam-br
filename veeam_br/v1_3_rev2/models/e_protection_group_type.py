from enum import StrEnum


class EProtectionGroupType(StrEnum):
    ADOBJECTS = "ADObjects"
    CLOUDMACHINES = "CloudMachines"
    CSVFILE = "CSVFile"
    INDIVIDUALCOMPUTERS = "IndividualComputers"
    IRIS = "Iris"
    MANUALLYADDED = "ManuallyAdded"
    MONGODB = "MongoDB"
    PREINSTALLEDAGENTS = "PreInstalledAgents"
    UNMANAGED = "Unmanaged"

    def __str__(self) -> str:
        return str(self.value)
