from enum import Enum


class EAgentRecoveryApplianceDevicesOrderColumn(str, Enum):
    DEVICENAME = "DeviceName"
    DEVICETYPE = "DeviceType"
    FRIENDLYNAME = "FriendlyName"
    HARDWAREID = "HardwareId"
    STATUS = "Status"

    def __str__(self) -> str:
        return str(self.value)
