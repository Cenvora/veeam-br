from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_managed_server_type import EManagedServerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RedHatOpenStackServerSpec")


@_attrs_define
class RedHatOpenStackServerSpec:
    """Settings for Red Hat OpenStack server.

    Attributes:
        name (str): Full DNS name or IP address of the server. For Red Hat OpenStack and Virtuozzo servers, specify the
            Keystone endpoint URL.
        description (str): Description of the server.
        type_ (EManagedServerType): Type of the server.
        credentials_id (UUID): ID of the credentials record used to connect to the Red Hat OpenStack server. To get the
            ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
        certificate_thumbprints (list[str] | Unset): Array of thumbprints of the certificates of the Red Hat OpenStack
            service endpoints that you trust. Required if the server uses self-signed certificates. To get the thumbprint of
            the Keystone certificate, run the [Request TLS Certificate or SSH
            Fingerprint](Connection#operation/GetConnectionCertificate) request. To get the thumbprints of the regional
            certificates, run the [Request Regional Service Endpoint
            Certificates](Connection#operation/GetServiceEndpointCertificates) request.
    """

    name: str
    description: str
    type_: EManagedServerType
    credentials_id: UUID
    certificate_thumbprints: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        type_ = self.type_.value

        credentials_id = str(self.credentials_id)

        certificate_thumbprints: list[str] | Unset = UNSET
        if not isinstance(self.certificate_thumbprints, Unset):
            certificate_thumbprints = self.certificate_thumbprints

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "type": type_,
                "credentialsId": credentials_id,
            }
        )
        if certificate_thumbprints is not UNSET:
            field_dict["certificateThumbprints"] = certificate_thumbprints

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        type_ = EManagedServerType(d.pop("type"))

        credentials_id = UUID(d.pop("credentialsId"))

        certificate_thumbprints = cast(
            list[str], d.pop("certificateThumbprints", UNSET)
        )

        red_hat_open_stack_server_spec = cls(
            name=name,
            description=description,
            type_=type_,
            credentials_id=credentials_id,
            certificate_thumbprints=certificate_thumbprints,
        )

        red_hat_open_stack_server_spec.additional_properties = d
        return red_hat_open_stack_server_spec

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
