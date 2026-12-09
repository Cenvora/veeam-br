from enum import Enum


class EEntraIdTenantPimOnboardingState(str, Enum):
    NOTONBOARDED = "NotOnboarded"
    ONBOARDED = "Onboarded"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
