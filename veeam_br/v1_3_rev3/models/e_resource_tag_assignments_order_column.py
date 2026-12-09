from enum import StrEnum


class EResourceTagAssignmentsOrderColumn(StrEnum):
    ENTITYNAME = "EntityName"
    ENTITYTYPE = "EntityType"

    def __str__(self) -> str:
        return str(self.value)
