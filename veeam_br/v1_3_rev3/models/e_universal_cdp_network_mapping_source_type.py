from enum import StrEnum


class EUniversalCdpNetworkMappingSourceType(StrEnum):
    DISCOVEREDCOMPUTER = "DiscoveredComputer"
    PHYSICALADAPTER = "PhysicalAdapter"

    def __str__(self) -> str:
        return str(self.value)
