from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EntraIDItemIncludeRestoreSpec")


@_attrs_define
class EntraIDItemIncludeRestoreSpec:
    """Microsoft Entra ID item that you want to restore.

    Attributes:
        item_id (str | Unset): Item ID. To get the ID, run the [Get Microsoft Entra ID Items](Backup-
            Browser#operation/BrowseEntraIdTenantMount) request.
        restore_point_id (UUID | Unset): Restore point ID. To get the ID, run the [Get Restore Points of Microsoft Entra
            ID Tenant](Backup-Browser#operation/BrowseEntraIdTenantBackupRestorePoints) or [Get Restore Points of Microsoft
            Entra ID Item](Backup-Browser#operation/BrowseEntraIdTenantRestorePoints) request.
    """

    item_id: str | Unset = UNSET
    restore_point_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_id = self.item_id

        restore_point_id: str | Unset = UNSET
        if not isinstance(self.restore_point_id, Unset):
            restore_point_id = str(self.restore_point_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if restore_point_id is not UNSET:
            field_dict["restorePointId"] = restore_point_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        item_id = d.pop("itemId", UNSET)

        _restore_point_id = d.pop("restorePointId", UNSET)
        restore_point_id: UUID | Unset
        if isinstance(_restore_point_id, Unset):
            restore_point_id = UNSET
        else:
            restore_point_id = UUID(_restore_point_id)

        entra_id_item_include_restore_spec = cls(
            item_id=item_id,
            restore_point_id=restore_point_id,
        )

        entra_id_item_include_restore_spec.additional_properties = d
        return entra_id_item_include_restore_spec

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
