from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_external_repository_owner_type import EExternalRepositoryOwnerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalRepositoryFolderOwnerModel")


@_attrs_define
class ExternalRepositoryFolderOwnerModel:
    """Product that currently owns the repository stored in the folder. The response does not contain this object if the
    folder has no owner or if Veeam Backup & Replication cannot read the owner.

        Attributes:
            is_this_server (bool): If `true`, this backup server is already the owner of the repository. If `false` and
                `ownerType` is `VBR`, another backup server owns the repository. To overwrite the owner, set the
                `overwriteOwner` query parameter to `true` when you add or edit the external repository. Requests that add Azure
                Blob, Azure Archive, Google Cloud Storage or Google Cloud Archive repositories do not support overwriting the
                owner.
            owner_type (EExternalRepositoryOwnerType): Type of the product that owns a public cloud repository, as recorded
                in the storage. `VBR` is a Veeam Backup & Replication server; the other values identify a Veeam Backup for AWS,
                Microsoft Azure or Google Cloud appliance. An owner type that Veeam Backup & Replication does not recognize is
                reported as `VMB`.
            description (str | Unset): Free-text description reported by the owner, usually the name of the owner server or
                appliance.
    """

    is_this_server: bool
    owner_type: EExternalRepositoryOwnerType
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_this_server = self.is_this_server

        owner_type = self.owner_type.value

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isThisServer": is_this_server,
                "ownerType": owner_type,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_this_server = d.pop("isThisServer")

        owner_type = EExternalRepositoryOwnerType(d.pop("ownerType"))

        description = d.pop("description", UNSET)

        external_repository_folder_owner_model = cls(
            is_this_server=is_this_server,
            owner_type=owner_type,
            description=description,
        )

        external_repository_folder_owner_model.additional_properties = d
        return external_repository_folder_owner_model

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
