from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppRegistrationTenantModel")


@_attrs_define
class AppRegistrationTenantModel:
    """Microsoft Entra ID tenant available to the signed-in user.

    Attributes:
        tenant_id (str): ID of the Microsoft Entra ID tenant.
        display_name (str | Unset): Name of the Microsoft Entra ID tenant.
        default_domain (str | Unset): Default domain of the Microsoft Entra ID tenant.
    """

    tenant_id: str
    display_name: str | Unset = UNSET
    default_domain: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_id = self.tenant_id

        display_name = self.display_name

        default_domain = self.default_domain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenantId": tenant_id,
            }
        )
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if default_domain is not UNSET:
            field_dict["defaultDomain"] = default_domain

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        tenant_id = d.pop("tenantId")

        display_name = d.pop("displayName", UNSET)

        default_domain = d.pop("defaultDomain", UNSET)

        app_registration_tenant_model = cls(
            tenant_id=tenant_id,
            display_name=display_name,
            default_domain=default_domain,
        )

        app_registration_tenant_model.additional_properties = d
        return app_registration_tenant_model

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
