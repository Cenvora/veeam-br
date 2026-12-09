from enum import Enum


class EUniversalCdpNetworkMappingSourceType(str, Enum):
    DISCOVEREDCOMPUTER = "DiscoveredComputer"
    PHYSICALADAPTER = "PhysicalAdapter"

    def __str__(self) -> str:
        return str(self.value)
