from enum import StrEnum


class EEntraIdTenantDeviceConfigurationType(StrEnum):
    DEVICECOMPLIANCEPOLICY = "DeviceCompliancePolicy"
    DEVICECONFIGURATIONPOLICY = "DeviceConfigurationPolicy"

    def __str__(self) -> str:
        return str(self.value)
