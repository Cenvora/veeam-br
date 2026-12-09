from enum import StrEnum


class EEntraIdSavedTenantItemType(StrEnum):
    ADMINISTRATIVEUNIT = "AdministrativeUnit"
    APPLICATION = "Application"
    ARMROLEASSIGNMENT = "ArmRoleAssignment"
    BITLOCKERRECOVERYKEY = "BitlockerRecoveryKey"
    CONDITIONALACCESSPOLICY = "ConditionalAccessPolicy"
    DEVICE = "Device"
    DEVICECOMPLIANCEPOLICY = "DeviceCompliancePolicy"
    DEVICECONFIGURATION = "DeviceConfiguration"
    GROUP = "Group"
    ORGCONTACT = "OrgContact"
    SCHEMAEXTENSION = "SchemaExtension"
    SERVICEPRINCIPAL = "ServicePrincipal"
    UNIFIEDROLEASSIGNMENT = "UnifiedRoleAssignment"
    UNIFIEDROLEASSIGNMENTSCHEDULE = "UnifiedRoleAssignmentSchedule"
    UNIFIEDROLEASSIGNMENTSCHEDULEINSTANCE = "UnifiedRoleAssignmentScheduleInstance"
    UNIFIEDROLEDEFINITION = "UnifiedRoleDefinition"
    UNIFIEDROLEELIGIBILITYSCHEDULE = "UnifiedRoleEligibilitySchedule"
    UNIFIEDROLEELIGIBILITYSCHEDULEINSTANCE = "UnifiedRoleEligibilityScheduleInstance"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
