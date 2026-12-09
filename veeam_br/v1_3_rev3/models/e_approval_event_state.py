from enum import StrEnum


class EApprovalEventState(StrEnum):
    APPROVED = "Approved"
    EXPIRED = "Expired"
    INFO = "Info"
    PENDING = "Pending"
    REJECTED = "Rejected"

    def __str__(self) -> str:
        return str(self.value)
