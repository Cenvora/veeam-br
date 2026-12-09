from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.resource_tag_deletion_spec import ResourceTagDeletionSpec


T = TypeVar("T", bound="InventoryResourceTagDeletionSpec")


@_attrs_define
class InventoryResourceTagDeletionSpec:
    """Settings for removing tags from an inventory object.

    Attributes:
        object_ (InventoryObjectModel): Inventory object properties.
        resource_tags (ResourceTagDeletionSpec): Settings for removing tags from an entity. If any of the specified tags
            does not exist or is not assigned to the entity, the request returns the 404 error, and no tags are removed.
    """

    object_: InventoryObjectModel
    resource_tags: ResourceTagDeletionSpec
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
        from ..models.resource_tag_deletion_spec import ResourceTagDeletionSpec

        d = dict(src_dict)
        object_ = InventoryObjectModel.from_dict(d.pop("object"))

        resource_tags = ResourceTagDeletionSpec.from_dict(d.pop("resourceTags"))

        inventory_resource_tag_deletion_spec = cls(
            object_=object_,
            resource_tags=resource_tags,
        )

        inventory_resource_tag_deletion_spec.additional_properties = d
        return inventory_resource_tag_deletion_spec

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
