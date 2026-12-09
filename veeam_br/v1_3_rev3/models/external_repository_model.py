from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalRepositoryModel")


@_attrs_define
class ExternalRepositoryModel:
    """External repository.

    Attributes:
        id (UUID): External repository ID.
        name (str): External repository name.
        type_ (ERepositoryType): Repository type.
        description (str | Unset): External repository description.
        path (str | Unset): Path to the external repository. The path format depends on the repository type.

            | Repository Type | Path Format |
            |---|---|
            | `AmazonS3External`, `AmazonS3GlacierExternal`, `VeeamDataCloudVaultAwsExternal` |
            `amazonS3://{bucket}/Veeam/Backup/{folder}` |
            | `AzureStorageExternal`, `AzureArchiveStorageExternal`, `VeeamDataCloudVaultAzureExternal` |
            `azureBlob://{storage account}/{container}/Veeam/Backup/{folder}` |
            | `GoogleCloudStorageExternal`, `GoogleArchiveStorageExternal` | `googleCS://{bucket}/Veeam/Backup/{folder}` |
    """

    id: UUID
    name: str
    type_: ERepositoryType
    description: str | Unset = UNSET
    path: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        description = self.description

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if path is not UNSET:
            field_dict["path"] = path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        description = d.pop("description", UNSET)

        path = d.pop("path", UNSET)

        external_repository_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            path=path,
        )

        external_repository_model.additional_properties = d
        return external_repository_model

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
