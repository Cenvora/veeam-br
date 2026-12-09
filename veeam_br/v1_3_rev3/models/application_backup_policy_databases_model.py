from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )


T = TypeVar("T", bound="ApplicationBackupPolicyDatabasesModel")


@_attrs_define
class ApplicationBackupPolicyDatabasesModel:
    """Objects included in and excluded from the backup policy scope.

    Attributes:
        includes (list[ApplicationBackupPolicyObjectModel]): Objects included in the backup policy scope.
        excludes (list[ApplicationBackupPolicyObjectModel] | Unset): Objects excluded from the backup policy scope. Each
            object must be within the scope defined in `includes`. Veeam Backup & Replication identifies each object by `id`
            only and ignores `type` and `parentContainerId`.
    """

    includes: list[ApplicationBackupPolicyObjectModel]
    excludes: list[ApplicationBackupPolicyObjectModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        includes = []
        for includes_item_data in self.includes:
            includes_item = includes_item_data.to_dict()
            includes.append(includes_item)

        excludes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = []
            for excludes_item_data in self.excludes:
                excludes_item = excludes_item_data.to_dict()
                excludes.append(excludes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "includes": includes,
            }
        )
        if excludes is not UNSET:
            field_dict["excludes"] = excludes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )

        d = dict(src_dict)
        includes = []
        _includes = d.pop("includes")
        for includes_item_data in _includes:
            includes_item = ApplicationBackupPolicyObjectModel.from_dict(
                includes_item_data
            )

            includes.append(includes_item)

        _excludes = d.pop("excludes", UNSET)
        excludes: list[ApplicationBackupPolicyObjectModel] | Unset = UNSET
        if _excludes is not UNSET:
            excludes = []
            for excludes_item_data in _excludes:
                excludes_item = ApplicationBackupPolicyObjectModel.from_dict(
                    excludes_item_data
                )

                excludes.append(excludes_item)

        application_backup_policy_databases_model = cls(
            includes=includes,
            excludes=excludes,
        )

        application_backup_policy_databases_model.additional_properties = d
        return application_backup_policy_databases_model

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
