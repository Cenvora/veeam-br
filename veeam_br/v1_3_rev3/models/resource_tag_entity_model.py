from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..models.e_resource_tag_entity_type import EResourceTagEntityType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagEntityModel")


@_attrs_define
class ResourceTagEntityModel:
    """Entity that matches the tag query. For inventory objects, the model also contains the platform.

    Attributes:
        entity_type (EResourceTagEntityType): Type of the tagged entity.
        entity_name (str): Display name of the matching entity.
        platform_type (EInventoryPlatformType | Unset): Platform type of inventory object.
    """

    entity_type: EResourceTagEntityType
    entity_name: str
    platform_type: EInventoryPlatformType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entity_type = self.entity_type.value

        entity_name = self.entity_name

        platform_type: str | Unset = UNSET
        if not isinstance(self.platform_type, Unset):
            platform_type = self.platform_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entityType": entity_type,
                "entityName": entity_name,
            }
        )
        if platform_type is not UNSET:
            field_dict["platformType"] = platform_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entity_type = EResourceTagEntityType(d.pop("entityType"))

        entity_name = d.pop("entityName")

        _platform_type = d.pop("platformType", UNSET)
        platform_type: EInventoryPlatformType | Unset
        if isinstance(_platform_type, Unset):
            platform_type = UNSET
        else:
            platform_type = EInventoryPlatformType(_platform_type)

        resource_tag_entity_model = cls(
            entity_type=entity_type,
            entity_name=entity_name,
            platform_type=platform_type,
        )

        resource_tag_entity_model.additional_properties = d
        return resource_tag_entity_model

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
