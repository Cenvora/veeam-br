from enum import StrEnum


class ERedHatOpenStackInventoryType(StrEnum):
    AVAILABILITYZONE = "AvailabilityZone"
    DOMAIN = "Domain"
    FLAVOR = "Flavor"
    HOST = "Host"
    NETWORK = "Network"
    OPENSTACK = "OpenStack"
    PROJECT = "Project"
    REGION = "Region"
    SECURITYGROUP = "SecurityGroup"
    STORAGECONTAINER = "StorageContainer"
    TAG = "Tag"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
