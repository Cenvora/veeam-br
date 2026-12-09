from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_option_model import BackupOptionModel


T = TypeVar("T", bound="BackupOptionsModel")


@_attrs_define
class BackupOptionsModel:
    """Backup options.

    Attributes:
        all_options (bool): If `true`, the role can use all backup job settings available in Veeam Backup & Replication.
            If `false`, the role is restricted to the backup job settings listed in the `backupOptions` property.
        backup_options (list[BackupOptionModel] | Unset): Backup job settings that the role can use. Required if
            `allOptions` is `false`.
    """

    all_options: bool
    backup_options: list[BackupOptionModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        all_options = self.all_options

        backup_options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.backup_options, Unset):
            backup_options = []
            for backup_options_item_data in self.backup_options:
                backup_options_item = backup_options_item_data.to_dict()
                backup_options.append(backup_options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allOptions": all_options,
            }
        )
        if backup_options is not UNSET:
            field_dict["backupOptions"] = backup_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_option_model import BackupOptionModel

        d = dict(src_dict)
        all_options = d.pop("allOptions")

        _backup_options = d.pop("backupOptions", UNSET)
        backup_options: list[BackupOptionModel] | Unset = UNSET
        if _backup_options is not UNSET:
            backup_options = []
            for backup_options_item_data in _backup_options:
                backup_options_item = BackupOptionModel.from_dict(
                    backup_options_item_data
                )

                backup_options.append(backup_options_item)

        backup_options_model = cls(
            all_options=all_options,
            backup_options=backup_options,
        )

        backup_options_model.additional_properties = d
        return backup_options_model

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
