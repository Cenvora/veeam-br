from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestBackupScopeItemModel")


@_attrs_define
class ActiveDirectoryForestBackupScopeItemModel:
    """Active Directory forest backup scope item.

    Attributes:
        forest_id (str): Active Directory forest ID.
        name (str | Unset): Active Directory forest name.
    """

    forest_id: str
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        forest_id = self.forest_id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "forestId": forest_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        forest_id = d.pop("forestId")

        name = d.pop("name", UNSET)

        active_directory_forest_backup_scope_item_model = cls(
            forest_id=forest_id,
            name=name,
        )

        active_directory_forest_backup_scope_item_model.additional_properties = d
        return active_directory_forest_backup_scope_item_model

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
