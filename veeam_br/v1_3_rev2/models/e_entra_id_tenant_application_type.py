from enum import StrEnum


class EEntraIdTenantApplicationType(StrEnum):
    APPREGISTRATION = "AppRegistration"
    ENTERPRISEREGISTRATION = "EnterpriseRegistration"

    def __str__(self) -> str:
        return str(self.value)
