from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_registration_tenant_sign_in_device_code_model import (
        AppRegistrationTenantSignInDeviceCodeModel,
    )


T = TypeVar("T", bound="AppRegistrationTenantSignInModel")


@_attrs_define
class AppRegistrationTenantSignInModel:
    """Sign-in requirements of the Microsoft Entra ID tenant.

    Attributes:
        interaction_required (bool): If `true`, the tenant requires an interactive sign-in, for example, because multi-
            factor authentication is enforced for the tenant. In this case, complete the sign-in with the returned
            `deviceCode`, then run the [Check Microsoft Entra ID Tenant Sign-In
            Requirements](Credentials#operation/PrepareAppRegistrationTenantSignIn) request again with the new verification
            code instead of the original one. A tenant can require a separate interactive sign-in for Microsoft Graph and
            for Azure Resource Manager, so repeat the check until the response contains `false`. If `false`, no further
            sign-in is required, and you can run the request that uses the verification code with the last obtained code.
        tenant_id (str): ID of the Microsoft Entra ID tenant that was checked.
        device_code (AppRegistrationTenantSignInDeviceCodeModel | Unset): Verification code required to complete an
            interactive sign-in to a Microsoft Entra ID tenant. The response contains the code only if `interactionRequired`
            is `true`.
    """

    interaction_required: bool
    tenant_id: str
    device_code: AppRegistrationTenantSignInDeviceCodeModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interaction_required = self.interaction_required

        tenant_id = self.tenant_id

        device_code: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_code, Unset):
            device_code = self.device_code.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "interactionRequired": interaction_required,
                "tenantId": tenant_id,
            }
        )
        if device_code is not UNSET:
            field_dict["deviceCode"] = device_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.app_registration_tenant_sign_in_device_code_model import (
            AppRegistrationTenantSignInDeviceCodeModel,
        )

        d = dict(src_dict)
        interaction_required = d.pop("interactionRequired")

        tenant_id = d.pop("tenantId")

        _device_code = d.pop("deviceCode", UNSET)
        device_code: AppRegistrationTenantSignInDeviceCodeModel | Unset
        if isinstance(_device_code, Unset):
            device_code = UNSET
        else:
            device_code = AppRegistrationTenantSignInDeviceCodeModel.from_dict(
                _device_code
            )

        app_registration_tenant_sign_in_model = cls(
            interaction_required=interaction_required,
            tenant_id=tenant_id,
            device_code=device_code,
        )

        app_registration_tenant_sign_in_model.additional_properties = d
        return app_registration_tenant_sign_in_model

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
