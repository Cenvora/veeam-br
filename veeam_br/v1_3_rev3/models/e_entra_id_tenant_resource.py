from enum import Enum


class EEntraIdTenantResource(str, Enum):
    ADMINISTRATIVEUNITS = "AdministrativeUnits"
    APPLICATIONS = "Applications"
    CONDITIONALACCESSPOLICIES = "ConditionalAccessPolicies"
    DEVICEMANAGEMENTROLEDEFINITIONS = "DeviceManagementRoleDefinitions"
    DEVICES = "Devices"
    GROUPS = "Groups"
    INTUNEPOLICIES = "IntunePolicies"
    LOGS = "Logs"
    ORGCONTACTS = "OrgContacts"
    ROLES = "Roles"
    USERS = "Users"

    def __str__(self) -> str:
        return str(self.value)
