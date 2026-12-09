from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.resource_tag_value_model import ResourceTagValueModel


T = TypeVar("T", bound="InventoryResourceTagAssignmentModel")


@_attrs_define
class InventoryResourceTagAssignmentModel:
    """Tags assigned directly to an inventory object.

    Attributes:
        item (InventoryObjectModel): Inventory object properties.
        resource_tags (list[ResourceTagValueModel]): Tags directly assigned to the inventory object.
    """

    item: InventoryObjectModel
    resource_tags: list[ResourceTagValueModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item = self.item.to_dict()

        resource_tags = []
        for resource_tags_item_data in self.resource_tags:
            resource_tags_item = resource_tags_item_data.to_dict()
            resource_tags.append(resource_tags_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "item": item,
                "resourceTags": resource_tags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.resource_tag_value_model import ResourceTagValueModel

        d = dict(src_dict)
        item = InventoryObjectModel.from_dict(d.pop("item"))

        resource_tags = []
        _resource_tags = d.pop("resourceTags")
        for resource_tags_item_data in _resource_tags:
            resource_tags_item = ResourceTagValueModel.from_dict(
                resource_tags_item_data
            )

            resource_tags.append(resource_tags_item)

        inventory_resource_tag_assignment_model = cls(
            item=item,
            resource_tags=resource_tags,
        )

        inventory_resource_tag_assignment_model.additional_properties = d
        return inventory_resource_tag_assignment_model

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
