from enum import StrEnum


class EResourceTagSource(StrEnum):
    DIRECT = "Direct"
    INHERITFROMPARENT = "InheritFromParent"
    PROPAGATEDFROMJOB = "PropagatedFromJob"
    PROPAGATEDFROMTOKEN = "PropagatedFromToken"

    def __str__(self) -> str:
        return str(self.value)
