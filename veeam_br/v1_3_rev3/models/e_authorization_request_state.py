from enum import Enum


class EAuthorizationRequestState(str, Enum):
    APPROVED = "Approved"
    EXPIRED = "Expired"
    NEW = "New"
    REJECTED = "Rejected"

    def __str__(self) -> str:
        return str(self.value)
