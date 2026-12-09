from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_veeam_data_cloud_vault_provider_type import (
    EVeeamDataCloudVaultProviderType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="VeeamDataCloudVaultStorageBrowserFilters")


@_attrs_define
class VeeamDataCloudVaultStorageBrowserFilters:
    """Hierarchy filters for Veeam Data Cloud Vault. Using the filters reduces not only the number of records in the
    response body but also the response time.

        Attributes:
            vault_name (str | Unset): Filters vaults by vault name.
            provider_type (EVeeamDataCloudVaultProviderType | Unset): Cloud provider hosting the Veeam Data Cloud Vault
                storage.
    """

    vault_name: str | Unset = UNSET
    provider_type: EVeeamDataCloudVaultProviderType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vault_name = self.vault_name

        provider_type: str | Unset = UNSET
        if not isinstance(self.provider_type, Unset):
            provider_type = self.provider_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vault_name is not UNSET:
            field_dict["vaultName"] = vault_name
        if provider_type is not UNSET:
            field_dict["providerType"] = provider_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vault_name = d.pop("vaultName", UNSET)

        _provider_type = d.pop("providerType", UNSET)
        provider_type: EVeeamDataCloudVaultProviderType | Unset
        if isinstance(_provider_type, Unset):
            provider_type = UNSET
        else:
            provider_type = EVeeamDataCloudVaultProviderType(_provider_type)

        veeam_data_cloud_vault_storage_browser_filters = cls(
            vault_name=vault_name,
            provider_type=provider_type,
        )

        veeam_data_cloud_vault_storage_browser_filters.additional_properties = d
        return veeam_data_cloud_vault_storage_browser_filters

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
