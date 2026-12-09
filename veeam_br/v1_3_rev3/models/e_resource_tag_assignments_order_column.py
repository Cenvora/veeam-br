from enum import Enum


class EResourceTagAssignmentsOrderColumn(str, Enum):
    ENTITYNAME = "EntityName"
    ENTITYTYPE = "EntityType"

    def __str__(self) -> str:
        return str(self.value)
