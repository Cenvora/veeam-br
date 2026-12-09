from enum import StrEnum


class EHelperApplianceTemplateStatus(StrEnum):
    DELETING = "Deleting"
    DEPLOYING = "Deploying"
    OK = "OK"
    OUTDATED = "Outdated"

    def __str__(self) -> str:
        return str(self.value)
