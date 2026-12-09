from enum import StrEnum


class EAuthorizationEventState(StrEnum):
    APPROVED = "Approved"
    COCKPITMESSAGE = "CockpitMessage"
    EXPIRED = "Expired"
    INFO = "Info"
    PENDING = "Pending"
    REJECTED = "Rejected"

    def __str__(self) -> str:
        return str(self.value)
