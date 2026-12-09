from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_managed_server_type import EManagedServerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceEndpointCertificatesSpec")


@_attrs_define
class ServiceEndpointCertificatesSpec:
    """Settings for getting the certificates of the regional service endpoints of an OpenStack server.

    Attributes:
        type_ (EManagedServerType): Type of the server.
        name (str): Keystone endpoint URL or full DNS name or IP address of the OpenStack server.
        credentials_id (UUID): ID of the credentials record used to connect to the OpenStack server. To get the ID, run
            the [Get All Credentials](Credentials#operation/GetAllCreds) request.
        certificate_thumbprint (str | Unset): Thumbprint of the Keystone endpoint certificate that you trust. Required
            if Veeam Backup & Replication does not trust the certificate yet. To get the certificate, run the [Request TLS
            Certificate or SSH Fingerprint](Connection#operation/GetConnectionCertificate) request. Veeam Backup &
            Replication sends the credentials only to the endpoints that use this certificate.
    """

    type_: EManagedServerType
    name: str
    credentials_id: UUID
    certificate_thumbprint: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        name = self.name

        credentials_id = str(self.credentials_id)

        certificate_thumbprint = self.certificate_thumbprint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
                "credentialsId": credentials_id,
            }
        )
        if certificate_thumbprint is not UNSET:
            field_dict["certificateThumbprint"] = certificate_thumbprint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = EManagedServerType(d.pop("type"))

        name = d.pop("name")

        credentials_id = UUID(d.pop("credentialsId"))

        certificate_thumbprint = d.pop("certificateThumbprint", UNSET)

        service_endpoint_certificates_spec = cls(
            type_=type_,
            name=name,
            credentials_id=credentials_id,
            certificate_thumbprint=certificate_thumbprint,
        )

        service_endpoint_certificates_spec.additional_properties = d
        return service_endpoint_certificates_spec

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
