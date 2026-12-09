from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.backup_options_model import BackupOptionsModel


T = TypeVar("T", bound="BackupPermissionsScopeModel")


@_attrs_define
class BackupPermissionsScopeModel:
    """Backup permissions scope.

    Attributes:
        backup_options (BackupOptionsModel): Backup options.
    """

    backup_options: BackupOptionsModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup_options = self.backup_options.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupOptions": backup_options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_options_model import BackupOptionsModel

        d = dict(src_dict)
        backup_options = BackupOptionsModel.from_dict(d.pop("backupOptions"))

        backup_permissions_scope_model = cls(
            backup_options=backup_options,
        )

        backup_permissions_scope_model.additional_properties = d
        return backup_permissions_scope_model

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
