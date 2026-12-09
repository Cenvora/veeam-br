from enum import StrEnum


class EAgentRecoveryApplianceDevicesOrderColumn(StrEnum):
    DEVICENAME = "DeviceName"
    DEVICETYPE = "DeviceType"
    FRIENDLYNAME = "FriendlyName"
    HARDWAREID = "HardwareId"
    STATUS = "Status"

    def __str__(self) -> str:
        return str(self.value)
