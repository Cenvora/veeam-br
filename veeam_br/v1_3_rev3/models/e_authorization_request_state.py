from enum import StrEnum


class EAuthorizationRequestState(StrEnum):
    APPROVED = "Approved"
    EXPIRED = "Expired"
    NEW = "New"
    REJECTED = "Rejected"

    def __str__(self) -> str:
        return str(self.value)
