from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.resource_tag_assign_spec import ResourceTagAssignSpec


T = TypeVar("T", bound="InventoryResourceTagAssignSpec")


@_attrs_define
class InventoryResourceTagAssignSpec:
    """Settings for assigning tags to an inventory object or replacing the tags of the object.

    Attributes:
        object_ (InventoryObjectModel): Inventory object properties.
        resource_tags (ResourceTagAssignSpec): Tag assignment settings. For a POST request, the settings contain the
            tags to assign. For a PUT request, the settings contain the complete set of tags that replaces the current tags.
            By default, the tag keys and values must already exist.
    """

    object_: InventoryObjectModel
    resource_tags: ResourceTagAssignSpec
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        resource_tags = self.resource_tags.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "resourceTags": resource_tags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.resource_tag_assign_spec import ResourceTagAssignSpec

        d = dict(src_dict)
        object_ = InventoryObjectModel.from_dict(d.pop("object"))

        resource_tags = ResourceTagAssignSpec.from_dict(d.pop("resourceTags"))

        inventory_resource_tag_assign_spec = cls(
            object_=object_,
            resource_tags=resource_tags,
        )

        inventory_resource_tag_assign_spec.additional_properties = d
        return inventory_resource_tag_assign_spec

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
