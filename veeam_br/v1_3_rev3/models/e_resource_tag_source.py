from enum import Enum


class EResourceTagSource(str, Enum):
    DIRECT = "Direct"
    INHERITFROMPARENT = "InheritFromParent"
    PROPAGATEDFROMJOB = "PropagatedFromJob"
    PROPAGATEDFROMTOKEN = "PropagatedFromToken"

    def __str__(self) -> str:
        return str(self.value)
