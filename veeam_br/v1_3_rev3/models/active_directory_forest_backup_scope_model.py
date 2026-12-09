from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_scope_workload_type import EInventoryScopeWorkloadType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_backup_scope_item_model import (
        ActiveDirectoryForestBackupScopeItemModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestBackupScopeModel")


@_attrs_define
class ActiveDirectoryForestBackupScopeModel:
    """Active Directory forest backup scope.

    Attributes:
        type_ (EInventoryScopeWorkloadType): Workload type.
        forests (list[ActiveDirectoryForestBackupScopeItemModel] | Unset): Array of Active Directory forests.
    """

    type_: EInventoryScopeWorkloadType
    forests: list[ActiveDirectoryForestBackupScopeItemModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        forests: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.forests, Unset):
            forests = []
            for forests_item_data in self.forests:
                forests_item = forests_item_data.to_dict()
                forests.append(forests_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if forests is not UNSET:
            field_dict["forests"] = forests

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_backup_scope_item_model import (
            ActiveDirectoryForestBackupScopeItemModel,
        )

        d = dict(src_dict)
        type_ = EInventoryScopeWorkloadType(d.pop("type"))

        _forests = d.pop("forests", UNSET)
        forests: list[ActiveDirectoryForestBackupScopeItemModel] | Unset = UNSET
        if _forests is not UNSET:
            forests = []
            for forests_item_data in _forests:
                forests_item = ActiveDirectoryForestBackupScopeItemModel.from_dict(
                    forests_item_data
                )

                forests.append(forests_item)

        active_directory_forest_backup_scope_model = cls(
            type_=type_,
            forests=forests,
        )

        active_directory_forest_backup_scope_model.additional_properties = d
        return active_directory_forest_backup_scope_model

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
