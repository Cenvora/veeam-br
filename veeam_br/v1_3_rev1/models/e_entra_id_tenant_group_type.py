from enum import StrEnum


class EEntraIdTenantGroupType(StrEnum):
    DISTRIBUTIONGROUP = "DistributionGroup"
    MAILENABLEDSECURITYGROUP = "MailEnabledSecurityGroup"
    MICROSOFT365GROUP = "Microsoft365Group"
    SECURITYGROUP = "SecurityGroup"

    def __str__(self) -> str:
        return str(self.value)
