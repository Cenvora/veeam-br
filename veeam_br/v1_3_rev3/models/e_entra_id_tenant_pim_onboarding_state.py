from enum import StrEnum


class EEntraIdTenantPimOnboardingState(StrEnum):
    NOTONBOARDED = "NotOnboarded"
    ONBOARDED = "Onboarded"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
