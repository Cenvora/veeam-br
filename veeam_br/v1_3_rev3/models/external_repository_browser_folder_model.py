from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_repository_folder_encryption_model import (
        ExternalRepositoryFolderEncryptionModel,
    )
    from ..models.external_repository_folder_owner_model import (
        ExternalRepositoryFolderOwnerModel,
    )


T = TypeVar("T", bound="ExternalRepositoryBrowserFolderModel")


@_attrs_define
class ExternalRepositoryBrowserFolderModel:
    """Storage folder that contains Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data and can be added
    as an external repository.

        Attributes:
            folder_name (str): Folder name. When you add an external repository, specify this value in the `folderName`
                property.
            owner (ExternalRepositoryFolderOwnerModel | Unset): Product that currently owns the repository stored in the
                folder. The response does not contain this object if the folder has no owner or if Veeam Backup & Replication
                cannot read the owner.
            encryption (ExternalRepositoryFolderEncryptionModel | Unset): Encryption detected on the repository stored in
                the folder. The response does not contain this object if Veeam Backup & Replication cannot determine the
                encryption state, that is, if the folder has no client record or has more than one. Veeam Backup & Replication
                cannot tell an unencrypted repository from an undetermined one, so it never returns `Disabled` and omits the
                object instead.
    """

    folder_name: str
    owner: ExternalRepositoryFolderOwnerModel | Unset = UNSET
    encryption: ExternalRepositoryFolderEncryptionModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folder_name = self.folder_name

        owner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.owner, Unset):
            owner = self.owner.to_dict()

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "folderName": folder_name,
            }
        )
        if owner is not UNSET:
            field_dict["owner"] = owner
        if encryption is not UNSET:
            field_dict["encryption"] = encryption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.external_repository_folder_encryption_model import (
            ExternalRepositoryFolderEncryptionModel,
        )
        from ..models.external_repository_folder_owner_model import (
            ExternalRepositoryFolderOwnerModel,
        )

        d = dict(src_dict)
        folder_name = d.pop("folderName")

        _owner = d.pop("owner", UNSET)
        owner: ExternalRepositoryFolderOwnerModel | Unset
        if isinstance(_owner, Unset):
            owner = UNSET
        else:
            owner = ExternalRepositoryFolderOwnerModel.from_dict(_owner)

        _encryption = d.pop("encryption", UNSET)
        encryption: ExternalRepositoryFolderEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = ExternalRepositoryFolderEncryptionModel.from_dict(_encryption)

        external_repository_browser_folder_model = cls(
            folder_name=folder_name,
            owner=owner,
            encryption=encryption,
        )

        external_repository_browser_folder_model.additional_properties = d
        return external_repository_browser_folder_model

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
