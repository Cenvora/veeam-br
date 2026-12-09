from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.restore_options_model import RestoreOptionsModel
    from ..models.restore_scope_backup_model import RestoreScopeBackupModel


T = TypeVar("T", bound="RestorePermissionsScopeModel")


@_attrs_define
class RestorePermissionsScopeModel:
    """Restore permissions scope.

    Attributes:
        restore_backup_scope (RestoreScopeBackupModel): Backup restore scope.
        restore_options (RestoreOptionsModel): Restore options.
    """

    restore_backup_scope: RestoreScopeBackupModel
    restore_options: RestoreOptionsModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_backup_scope = self.restore_backup_scope.to_dict()

        restore_options = self.restore_options.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restoreBackupScope": restore_backup_scope,
                "restoreOptions": restore_options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.restore_options_model import RestoreOptionsModel
        from ..models.restore_scope_backup_model import RestoreScopeBackupModel

        d = dict(src_dict)
        restore_backup_scope = RestoreScopeBackupModel.from_dict(
            d.pop("restoreBackupScope")
        )

        restore_options = RestoreOptionsModel.from_dict(d.pop("restoreOptions"))

        restore_permissions_scope_model = cls(
            restore_backup_scope=restore_backup_scope,
            restore_options=restore_options,
        )

        restore_permissions_scope_model.additional_properties = d
        return restore_permissions_scope_model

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
