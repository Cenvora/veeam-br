from enum import StrEnum


class EEntraIdTenantItemType(StrEnum):
    ADMINUNIT = "AdminUnit"
    APPLICATION = "Application"
    CONDITIONALACCESSPOLICY = "ConditionalAccessPolicy"
    DEVICE = "Device"
    DEVICECONFIGURATION = "DeviceConfiguration"
    DEVICEMANAGEMENTROLEDEFINITION = "DeviceManagementRoleDefinition"
    GROUP = "Group"
    ORGCONTACT = "OrgContact"
    ROLE = "Role"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
