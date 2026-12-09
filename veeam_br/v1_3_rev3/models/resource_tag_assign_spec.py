from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_tag_value_spec import ResourceTagValueSpec


T = TypeVar("T", bound="ResourceTagAssignSpec")


@_attrs_define
class ResourceTagAssignSpec:
    """Tag assignment settings. For a POST request, the settings contain the tags to assign. For a PUT request, the
    settings contain the complete set of tags that replaces the current tags. By default, the tag keys and values must
    already exist.

        Attributes:
            tags (list[ResourceTagValueSpec]): Array of tags to assign. Each item specifies a key and a value. In a PUT
                request, an empty array removes all tags of the entity, including the Location tag.
            create_tag_definition (bool | Unset): If `true`, Veeam Backup & Replication creates a tag definition with
                default settings for a key that has no definition. If `false`, the request fails if the key does not exist.
                Default: False.
            create_tag_value (bool | Unset): If `true`, Veeam Backup & Replication creates a tag value that does not exist.
                If `false`, the request fails if the value does not exist. Default: False.
    """

    tags: list[ResourceTagValueSpec]
    create_tag_definition: bool | Unset = False
    create_tag_value: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tags = []
        for tags_item_data in self.tags:
            tags_item = tags_item_data.to_dict()
            tags.append(tags_item)

        create_tag_definition = self.create_tag_definition

        create_tag_value = self.create_tag_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tags": tags,
            }
        )
        if create_tag_definition is not UNSET:
            field_dict["createTagDefinition"] = create_tag_definition
        if create_tag_value is not UNSET:
            field_dict["createTagValue"] = create_tag_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resource_tag_value_spec import ResourceTagValueSpec

        d = dict(src_dict)
        tags = []
        _tags = d.pop("tags")
        for tags_item_data in _tags:
            tags_item = ResourceTagValueSpec.from_dict(tags_item_data)

            tags.append(tags_item)

        create_tag_definition = d.pop("createTagDefinition", UNSET)

        create_tag_value = d.pop("createTagValue", UNSET)

        resource_tag_assign_spec = cls(
            tags=tags,
            create_tag_definition=create_tag_definition,
            create_tag_value=create_tag_value,
        )

        resource_tag_assign_spec.additional_properties = d
        return resource_tag_assign_spec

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
