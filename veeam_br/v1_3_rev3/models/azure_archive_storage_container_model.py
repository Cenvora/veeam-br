from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_azure_archive_access_tier import EAzureArchiveAccessTier
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_storage_immutability_model import (
        ObjectStorageImmutabilityModel,
    )


T = TypeVar("T", bound="AzureArchiveStorageContainerModel")


@_attrs_define
class AzureArchiveStorageContainerModel:
    """Microsoft Azure Archive container where backup data is stored.

    Attributes:
        container_name (str): Name of an Microsoft Azure Archive container.
        folder_name (str): Name of the folder to which the object storage repository is mapped.
        immutability (ObjectStorageImmutabilityModel | Unset): Object storage immutability.
        access_tier (EAzureArchiveAccessTier | Unset): Access tier of the Microsoft Azure Archive storage container. If
            you do not specify the access tier when you edit the repository, the current access tier is kept.
    """

    container_name: str
    folder_name: str
    immutability: ObjectStorageImmutabilityModel | Unset = UNSET
    access_tier: EAzureArchiveAccessTier | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        container_name = self.container_name

        folder_name = self.folder_name

        immutability: dict[str, Any] | Unset = UNSET
        if not isinstance(self.immutability, Unset):
            immutability = self.immutability.to_dict()

        access_tier: str | Unset = UNSET
        if not isinstance(self.access_tier, Unset):
            access_tier = self.access_tier.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "containerName": container_name,
                "folderName": folder_name,
            }
        )
        if immutability is not UNSET:
            field_dict["immutability"] = immutability
        if access_tier is not UNSET:
            field_dict["accessTier"] = access_tier

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_storage_immutability_model import (
            ObjectStorageImmutabilityModel,
        )

        d = dict(src_dict)
        container_name = d.pop("containerName")

        folder_name = d.pop("folderName")

        _immutability = d.pop("immutability", UNSET)
        immutability: ObjectStorageImmutabilityModel | Unset
        if isinstance(_immutability, Unset):
            immutability = UNSET
        else:
            immutability = ObjectStorageImmutabilityModel.from_dict(_immutability)

        _access_tier = d.pop("accessTier", UNSET)
        access_tier: EAzureArchiveAccessTier | Unset
        if isinstance(_access_tier, Unset):
            access_tier = UNSET
        else:
            access_tier = EAzureArchiveAccessTier(_access_tier)

        azure_archive_storage_container_model = cls(
            container_name=container_name,
            folder_name=folder_name,
            immutability=immutability,
            access_tier=access_tier,
        )

        azure_archive_storage_container_model.additional_properties = d
        return azure_archive_storage_container_model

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
