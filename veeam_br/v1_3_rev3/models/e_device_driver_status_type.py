from enum import Enum


class EDeviceDriverStatusType(str, Enum):
    DRIVERAVAILABLE = "DriverAvailable"
    DRIVERMISSING = "DriverMissing"
    INSTALLED = "Installed"
    UNKNOWN = "Unknown"
    UNKNOWNWITHDRIVER = "UnknownWithDriver"

    def __str__(self) -> str:
        return str(self.value)
