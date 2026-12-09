from enum import StrEnum


class EDeviceDriverStatusType(StrEnum):
    DRIVERAVAILABLE = "DriverAvailable"
    DRIVERMISSING = "DriverMissing"
    INSTALLED = "Installed"
    UNKNOWN = "Unknown"
    UNKNOWNWITHDRIVER = "UnknownWithDriver"

    def __str__(self) -> str:
        return str(self.value)
