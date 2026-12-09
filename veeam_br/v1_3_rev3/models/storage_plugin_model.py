from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StoragePluginModel")


@_attrs_define
class StoragePluginModel:
    """Storage plug-in installed on the backup server.

    Attributes:
        id (UUID): Storage plug-in ID.
        storage_type_name (str): Type of the storage plug-in, for example, `HPE-Nimble` or `NetApp`. The value does not
            change.
        display_name (str): Display name of the storage plug-in.
        description (str | Unset): Storage plug-in description.
        icon (str | Unset): Base64-encoded PNG image of the storage plug-in, provided by the storage vendor.
    """

    id: UUID
    storage_type_name: str
    display_name: str
    description: str | Unset = UNSET
    icon: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        storage_type_name = self.storage_type_name

        display_name = self.display_name

        description = self.description

        icon = self.icon

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "storageTypeName": storage_type_name,
                "displayName": display_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        storage_type_name = d.pop("storageTypeName")

        display_name = d.pop("displayName")

        description = d.pop("description", UNSET)

        icon = d.pop("icon", UNSET)

        storage_plugin_model = cls(
            id=id,
            storage_type_name=storage_type_name,
            display_name=display_name,
            description=description,
            icon=icon,
        )

        storage_plugin_model.additional_properties = d
        return storage_plugin_model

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
