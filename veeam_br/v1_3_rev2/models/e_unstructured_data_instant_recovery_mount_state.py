from enum import StrEnum


class EUnstructuredDataInstantRecoveryMountState(StrEnum):
    PUBLISHED = "Published"
    PUBLISHFAILED = "PublishFailed"
    PUBLISHING = "Publishing"
    UNPUBLISHED = "Unpublished"
    UNPUBLISHFAILED = "UnpublishFailed"
    UNPUBLISHING = "Unpublishing"

    def __str__(self) -> str:
        return str(self.value)
