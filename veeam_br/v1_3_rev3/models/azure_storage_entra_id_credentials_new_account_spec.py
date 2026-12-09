from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureStorageEntraIdCredentialsNewAccountSpec")


@_attrs_define
class AzureStorageEntraIdCredentialsNewAccountSpec:
    """New Microsoft Entra ID app registration.

    Attributes:
        verification_code (str): Single-use verification code. To get the code, run the [Get Microsoft Entra ID
            Verification Code](Credentials#operation/RequestAppRegistrationByDeviceCode) request. Before you add the
            credentials record, use this code to sign in on the https://microsoft.com/devicelogin page.
        tenant_id (str | Unset): ID of a Microsoft Entra ID tenant to register the application in. To get the tenants
            available to the signed-in user, run the [Get Microsoft Entra ID Tenants Available for App
            Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request. If you do not specify the
            tenant, the application is registered in the tenant that the user signed in to. Before you register the
            application in another tenant, run the [Check Microsoft Entra ID Tenant Sign-In
            Requirements](Credentials#operation/PrepareAppRegistrationTenantSignIn) request and complete every interactive
            sign-in that the tenant requires. Then specify the last obtained verification code in `verificationCode`.
    """

    verification_code: str
    tenant_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        verification_code = self.verification_code

        tenant_id = self.tenant_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "verificationCode": verification_code,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenantId"] = tenant_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        verification_code = d.pop("verificationCode")

        tenant_id = d.pop("tenantId", UNSET)

        azure_storage_entra_id_credentials_new_account_spec = cls(
            verification_code=verification_code,
            tenant_id=tenant_id,
        )

        azure_storage_entra_id_credentials_new_account_spec.additional_properties = d
        return azure_storage_entra_id_credentials_new_account_spec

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
