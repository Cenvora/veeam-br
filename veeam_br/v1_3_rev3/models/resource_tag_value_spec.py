from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagValueSpec")


@_attrs_define
class ResourceTagValueSpec:
    """Tag value settings. Specify the tag definition with the `key` or `resourceTagDefinitionId` property.

    Attributes:
        value (str): Tag value. The value can be up to 127 characters long.
        key (str | Unset): Key of the tag definition. Specify either this property or the `resourceTagDefinitionId`
            property.
        resource_tag_definition_id (UUID | Unset): Tag definition ID. Specify either this property or the `key`
            property. To get the ID, run the [Get All Tag Definitions](Resource-Tags#operation/GetResourceTagDefinitionList)
            request.
    """

    value: str
    key: str | Unset = UNSET
    resource_tag_definition_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        key = self.key

        resource_tag_definition_id: str | Unset = UNSET
        if not isinstance(self.resource_tag_definition_id, Unset):
            resource_tag_definition_id = str(self.resource_tag_definition_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
            }
        )
        if key is not UNSET:
            field_dict["key"] = key
        if resource_tag_definition_id is not UNSET:
            field_dict["resourceTagDefinitionId"] = resource_tag_definition_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        key = d.pop("key", UNSET)

        _resource_tag_definition_id = d.pop("resourceTagDefinitionId", UNSET)
        resource_tag_definition_id: UUID | Unset
        if isinstance(_resource_tag_definition_id, Unset):
            resource_tag_definition_id = UNSET
        else:
            resource_tag_definition_id = UUID(_resource_tag_definition_id)

        resource_tag_value_spec = cls(
            value=value,
            key=key,
            resource_tag_definition_id=resource_tag_definition_id,
        )

        resource_tag_value_spec.additional_properties = d
        return resource_tag_value_spec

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
