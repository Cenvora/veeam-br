from enum import StrEnum


class EEntraIdTenantResource(StrEnum):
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
