from enum import StrEnum


class EAgentHierarchyType(StrEnum):
    CLUSTERS = "Clusters"
    COMPUTERS = "Computers"

    def __str__(self) -> str:
        return str(self.value)
