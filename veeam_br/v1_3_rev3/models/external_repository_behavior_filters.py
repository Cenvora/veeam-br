from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalRepositoryBehaviorFilters")


@_attrs_define
class ExternalRepositoryBehaviorFilters:
    """Additional settings for adding and editing external repositories.

    Attributes:
        overwrite_owner (bool | Unset): If `true`, Veeam Backup & Replication overwrites the owner of the external
            repository. If you add an Azure Blob, Azure Archive, Google Cloud Storage or Google Cloud Archive repository,
            the request fails if the value is `true`. If you edit a repository, the property applies only if the request
            changes the credentials and another backup server owns the repository. If you edit a Veeam Data Cloud Vault
            repository, the repository owner is overwritten only if the repository has no credentials and another backup
            server owns it. For a Veeam Data Cloud Vault repository on Amazon S3, if another backup appliance owns the
            storage vault, `true` also transfers the ownership to the backup appliance associated with the repository;
            backup policies of the previous owner start failing.
    """

    overwrite_owner: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        overwrite_owner = self.overwrite_owner

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if overwrite_owner is not UNSET:
            field_dict["overwriteOwner"] = overwrite_owner

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        overwrite_owner = d.pop("overwriteOwner", UNSET)

        external_repository_behavior_filters = cls(
            overwrite_owner=overwrite_owner,
        )

        external_repository_behavior_filters.additional_properties = d
        return external_repository_behavior_filters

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
