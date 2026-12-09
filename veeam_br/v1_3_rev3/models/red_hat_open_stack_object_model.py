from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..models.e_red_hat_open_stack_inventory_type import ERedHatOpenStackInventoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_acl_info import ObjectAclInfo
    from ..models.resource_tag_value_model import ResourceTagValueModel


T = TypeVar("T", bound="RedHatOpenStackObjectModel")


@_attrs_define
class RedHatOpenStackObjectModel:
    """Red Hat OpenStack object.

    Attributes:
        platform (EInventoryPlatformType): Platform type of inventory object.
        name (str): Name of the Red Hat OpenStack object.
        type_ (ERedHatOpenStackInventoryType): Type of Red Hat OpenStack object.
        object_id (str): ID of the Red Hat OpenStack object.
        size (str | Unset): Object size.
        resource_tags (list[ResourceTagValueModel] | Unset): Array of tags assigned to the object. The response contains
            the property only if `populateResourceTags` is set to `true` in the request.
        host_name (str | Unset): Hostname of the Red Hat OpenStack object.
        cluster_id (str | Unset): Cluster ID of the Red Hat OpenStack object.
        domain_id (str | Unset): Identity domain ID. The response contains the property only for objects of the
            `Project` and `VirtualMachine` types and for objects of the `Network` and `SecurityGroup` types that belong to a
            project. The property identifies the parent domain of the object.
        project_id (str | Unset): Project ID. The response contains the property only for objects of the
            `VirtualMachine` type and for objects of the `Network` and `SecurityGroup` types that belong to a project. The
            property identifies the parent project of the object.
        region_id (str | Unset): Region ID. For an object of the `Region` type, the property contains the ID of the
            region itself. For objects of the `AvailabilityZone`, `Host`, `Network`, `StorageContainer`, `Flavor` and
            `SecurityGroup` types, the property identifies the parent region.
        availability_zone_id (str | Unset): Availability zone ID. The response contains the property only for objects of
            the `Host` type. The property identifies the parent availability zone of the host and equals the `objectId` of
            the corresponding `AvailabilityZone` object.
        acl_info (ObjectAclInfo | Unset): ACL-based object availability information.
        reference (str | Unset): Unique reference of the object in the plug-in inventory.
        parent_references (list[str] | Unset): References of the parent objects in the inventory topology. An object can
            have one or more parent objects.
    """

    platform: EInventoryPlatformType
    name: str
    type_: ERedHatOpenStackInventoryType
    object_id: str
    size: str | Unset = UNSET
    resource_tags: list[ResourceTagValueModel] | Unset = UNSET
    host_name: str | Unset = UNSET
    cluster_id: str | Unset = UNSET
    domain_id: str | Unset = UNSET
    project_id: str | Unset = UNSET
    region_id: str | Unset = UNSET
    availability_zone_id: str | Unset = UNSET
    acl_info: ObjectAclInfo | Unset = UNSET
    reference: str | Unset = UNSET
    parent_references: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        name = self.name

        type_ = self.type_.value

        object_id = self.object_id

        size = self.size

        resource_tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resource_tags, Unset):
            resource_tags = []
            for resource_tags_item_data in self.resource_tags:
                resource_tags_item = resource_tags_item_data.to_dict()
                resource_tags.append(resource_tags_item)

        host_name = self.host_name

        cluster_id = self.cluster_id

        domain_id = self.domain_id

        project_id = self.project_id

        region_id = self.region_id

        availability_zone_id = self.availability_zone_id

        acl_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acl_info, Unset):
            acl_info = self.acl_info.to_dict()

        reference = self.reference

        parent_references: list[str] | Unset = UNSET
        if not isinstance(self.parent_references, Unset):
            parent_references = self.parent_references

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "name": name,
                "type": type_,
                "objectId": object_id,
            }
        )
        if size is not UNSET:
            field_dict["size"] = size
        if resource_tags is not UNSET:
            field_dict["resourceTags"] = resource_tags
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if cluster_id is not UNSET:
            field_dict["clusterId"] = cluster_id
        if domain_id is not UNSET:
            field_dict["domainId"] = domain_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if availability_zone_id is not UNSET:
            field_dict["availabilityZoneId"] = availability_zone_id
        if acl_info is not UNSET:
            field_dict["aclInfo"] = acl_info
        if reference is not UNSET:
            field_dict["reference"] = reference
        if parent_references is not UNSET:
            field_dict["parentReferences"] = parent_references

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_acl_info import ObjectAclInfo
        from ..models.resource_tag_value_model import ResourceTagValueModel

        d = dict(src_dict)
        platform = EInventoryPlatformType(d.pop("platform"))

        name = d.pop("name")

        type_ = ERedHatOpenStackInventoryType(d.pop("type"))

        object_id = d.pop("objectId")

        size = d.pop("size", UNSET)

        _resource_tags = d.pop("resourceTags", UNSET)
        resource_tags: list[ResourceTagValueModel] | Unset = UNSET
        if _resource_tags is not UNSET:
            resource_tags = []
            for resource_tags_item_data in _resource_tags:
                resource_tags_item = ResourceTagValueModel.from_dict(
                    resource_tags_item_data
                )

                resource_tags.append(resource_tags_item)

        host_name = d.pop("hostName", UNSET)

        cluster_id = d.pop("clusterId", UNSET)

        domain_id = d.pop("domainId", UNSET)

        project_id = d.pop("projectId", UNSET)

        region_id = d.pop("regionId", UNSET)

        availability_zone_id = d.pop("availabilityZoneId", UNSET)

        _acl_info = d.pop("aclInfo", UNSET)
        acl_info: ObjectAclInfo | Unset
        if isinstance(_acl_info, Unset):
            acl_info = UNSET
        else:
            acl_info = ObjectAclInfo.from_dict(_acl_info)

        reference = d.pop("reference", UNSET)

        parent_references = cast(list[str], d.pop("parentReferences", UNSET))

        red_hat_open_stack_object_model = cls(
            platform=platform,
            name=name,
            type_=type_,
            object_id=object_id,
            size=size,
            resource_tags=resource_tags,
            host_name=host_name,
            cluster_id=cluster_id,
            domain_id=domain_id,
            project_id=project_id,
            region_id=region_id,
            availability_zone_id=availability_zone_id,
            acl_info=acl_info,
            reference=reference,
            parent_references=parent_references,
        )

        red_hat_open_stack_object_model.additional_properties = d
        return red_hat_open_stack_object_model

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
