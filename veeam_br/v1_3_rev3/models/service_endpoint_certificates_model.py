from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_endpoint_certificate_model import (
        ServiceEndpointCertificateModel,
    )


T = TypeVar("T", bound="ServiceEndpointCertificatesModel")


@_attrs_define
class ServiceEndpointCertificatesModel:
    """Certificates of the service endpoints of an OpenStack server.

    Attributes:
        certificates (list[ServiceEndpointCertificateModel]): Array of certificates of the Keystone endpoint and the
            regional service endpoints.
    """

    certificates: list[ServiceEndpointCertificateModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        certificates = []
        for certificates_item_data in self.certificates:
            certificates_item = certificates_item_data.to_dict()
            certificates.append(certificates_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "certificates": certificates,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.service_endpoint_certificate_model import (
            ServiceEndpointCertificateModel,
        )

        d = dict(src_dict)
        certificates = []
        _certificates = d.pop("certificates")
        for certificates_item_data in _certificates:
            certificates_item = ServiceEndpointCertificateModel.from_dict(
                certificates_item_data
            )

            certificates.append(certificates_item)

        service_endpoint_certificates_model = cls(
            certificates=certificates,
        )

        service_endpoint_certificates_model.additional_properties = d
        return service_endpoint_certificates_model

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
