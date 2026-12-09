from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_azure_region_type import EAzureRegionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureComputeCredentialsNewAccountSpec")


@_attrs_define
class AzureComputeCredentialsNewAccountSpec:
    """New Microsoft Entra ID app registration.

    Attributes:
        region (EAzureRegionType): Microsoft Azure region.
        verification_code (str): Single-use verification code. Use this code to sign in on the
            https://microsoft.com/devicelogin page.
        tenant_id (str | Unset): ID of a Microsoft Entra ID tenant to register the application in. To get the tenants
            available to the signed-in user, run the [Get Microsoft Entra ID Tenants Available for App
            Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request. If you do not specify the
            tenant, the application is registered in the tenant that the user signed in to.
    """

    region: EAzureRegionType
    verification_code: str
    tenant_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region = self.region.value

        verification_code = self.verification_code

        tenant_id = self.tenant_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "region": region,
                "verificationCode": verification_code,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenantId"] = tenant_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = EAzureRegionType(d.pop("region"))

        verification_code = d.pop("verificationCode")

        tenant_id = d.pop("tenantId", UNSET)

        azure_compute_credentials_new_account_spec = cls(
            region=region,
            verification_code=verification_code,
            tenant_id=tenant_id,
        )

        azure_compute_credentials_new_account_spec.additional_properties = d
        return azure_compute_credentials_new_account_spec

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
