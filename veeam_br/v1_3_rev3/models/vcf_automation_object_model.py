from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..models.e_vcf_automation_inventory_type import EVcfAutomationInventoryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.common_meta_info import CommonMetaInfo
    from ..models.object_acl_info import ObjectAclInfo
    from ..models.resource_tag_value_model import ResourceTagValueModel


T = TypeVar("T", bound="VcfAutomationObjectModel")


@_attrs_define
class VcfAutomationObjectModel:
    """VMware Cloud Foundation Automation (VCF Automation) object.

    Attributes:
        platform (EInventoryPlatformType): Platform type of inventory object.
        name (str): Name of the VCF Automation object.
        type_ (EVcfAutomationInventoryType): Type of the VMware Cloud Foundation Automation (VCF Automation) object.
        urn (str): Uniform Resource Name (URN) of the object.
        size (str | Unset): Object size.
        resource_tags (list[ResourceTagValueModel] | Unset): Array of tags assigned to the object. The response contains
            the property only if `populateResourceTags` is set to `true` in the request.
        host_name (str | Unset): Name of the VCF Automation server that hosts the object. When you browse the inventory,
            the response always contains this property. In the details of a custom role whose scope includes an object of a
            removed VCF Automation server, the response does not contain this property. In this case, `urn` identifies the
            object, and you can remove the object from the role scope.
        object_id (str | Unset): ID of the VCF Automation object. Depending on the object type, the ID is the
            organization URN, the project ID, the stable ID of the Cloud Consumption Interface (CCI) namespace (not the
            Kubernetes namespace name), the managed object reference of the VM, the storage policy ID (PBM profile ID), the
            managed object reference of the datastore or the NSX network name.<p>For a network, the ID is the network name,
            not the UID, because VCF Automation accepts only the network name in requests. The `metadata` property contains
            the UID of the network.</p><p>The response contains this property for every browsed object. If you specify the
            object in a role scope, you can omit this property because `urn` identifies the object. If you specify the
            property, the value must match `urn`.</p>
        metadata (list[CommonMetaInfo] | Unset): Array of meta information about the VCF Automation object model.
        acl_info (ObjectAclInfo | Unset): ACL-based object availability information.
    """

    platform: EInventoryPlatformType
    name: str
    type_: EVcfAutomationInventoryType
    urn: str
    size: str | Unset = UNSET
    resource_tags: list[ResourceTagValueModel] | Unset = UNSET
    host_name: str | Unset = UNSET
    object_id: str | Unset = UNSET
    metadata: list[CommonMetaInfo] | Unset = UNSET
    acl_info: ObjectAclInfo | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        name = self.name

        type_ = self.type_.value

        urn = self.urn

        size = self.size

        resource_tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resource_tags, Unset):
            resource_tags = []
            for resource_tags_item_data in self.resource_tags:
                resource_tags_item = resource_tags_item_data.to_dict()
                resource_tags.append(resource_tags_item)

        host_name = self.host_name

        object_id = self.object_id

        metadata: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = []
            for metadata_item_data in self.metadata:
                metadata_item = metadata_item_data.to_dict()
                metadata.append(metadata_item)

        acl_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acl_info, Unset):
            acl_info = self.acl_info.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "name": name,
                "type": type_,
                "urn": urn,
            }
        )
        if size is not UNSET:
            field_dict["size"] = size
        if resource_tags is not UNSET:
            field_dict["resourceTags"] = resource_tags
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if object_id is not UNSET:
            field_dict["objectId"] = object_id
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if acl_info is not UNSET:
            field_dict["aclInfo"] = acl_info

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.common_meta_info import CommonMetaInfo
        from ..models.object_acl_info import ObjectAclInfo
        from ..models.resource_tag_value_model import ResourceTagValueModel

        d = dict(src_dict)
        platform = EInventoryPlatformType(d.pop("platform"))

        name = d.pop("name")

        type_ = EVcfAutomationInventoryType(d.pop("type"))

        urn = d.pop("urn")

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

        object_id = d.pop("objectId", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: list[CommonMetaInfo] | Unset = UNSET
        if _metadata is not UNSET:
            metadata = []
            for metadata_item_data in _metadata:
                metadata_item = CommonMetaInfo.from_dict(metadata_item_data)

                metadata.append(metadata_item)

        _acl_info = d.pop("aclInfo", UNSET)
        acl_info: ObjectAclInfo | Unset
        if isinstance(_acl_info, Unset):
            acl_info = UNSET
        else:
            acl_info = ObjectAclInfo.from_dict(_acl_info)

        vcf_automation_object_model = cls(
            platform=platform,
            name=name,
            type_=type_,
            urn=urn,
            size=size,
            resource_tags=resource_tags,
            host_name=host_name,
            object_id=object_id,
            metadata=metadata,
            acl_info=acl_info,
        )

        vcf_automation_object_model.additional_properties = d
        return vcf_automation_object_model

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
