from enum import StrEnum


class EInstanceWorkloadsFiltersOrderColumn(StrEnum):
    HOSTNAME = "HostName"
    INSTANCEID = "InstanceId"
    NAME = "Name"
    TYPE = "Type"
    USEDINSTANCESNUMBER = "UsedInstancesNumber"

    def __str__(self) -> str:
        return str(self.value)
