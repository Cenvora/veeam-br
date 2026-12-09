from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AzureComputeLinuxSupportModel")


@_attrs_define
class AzureComputeLinuxSupportModel:
    """Direct restore of Linux-based machines to Microsoft Azure.

    Attributes:
        is_enabled (bool): If `true`, at least one Linux-based helper appliance is configured for the account, and
            direct restore of Linux-based machines is available. If `false`, the account has no helper appliance. Veeam
            Backup & Replication ignores this value in the [Edit Cloud Credentials
            Record](Credentials#operation/UpdateCloudCreds) request. To enable direct restore, run the [Add Helper
            Appliance](Credentials#operation/CreateCloudCredsHelperAppliance) request. To disable direct restore, remove all
            helper appliances of the account with the [Remove Helper
            Appliances](Credentials#operation/RemoveCloudCredsHelperAppliances) request.
    """

    is_enabled: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        azure_compute_linux_support_model = cls(
            is_enabled=is_enabled,
        )

        azure_compute_linux_support_model.additional_properties = d
        return azure_compute_linux_support_model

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
