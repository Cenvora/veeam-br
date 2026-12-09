from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceEndpointCertificateModel")


@_attrs_define
class ServiceEndpointCertificateModel:
    """Certificate of a service endpoint of an OpenStack server.

    Attributes:
        thumbprint (str): Thumbprint of the certificate.
        is_trusted (bool): If `true`, the certificate is trusted.
        region_id (str | Unset): ID of the region whose service endpoint uses the certificate. The response does not
            contain the property for the Keystone endpoint.
        serial_number (str | Unset): Serial number of the certificate.
        subject (str | Unset): Subject of the certificate.
        issued_by (str | Unset): Name of the certificate issuer.
        valid_from (datetime.datetime | Unset): Date and time when the certificate becomes valid.
        valid_by (datetime.datetime | Unset): Date and time when the certificate expires.
    """

    thumbprint: str
    is_trusted: bool
    region_id: str | Unset = UNSET
    serial_number: str | Unset = UNSET
    subject: str | Unset = UNSET
    issued_by: str | Unset = UNSET
    valid_from: datetime.datetime | Unset = UNSET
    valid_by: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        thumbprint = self.thumbprint

        is_trusted = self.is_trusted

        region_id = self.region_id

        serial_number = self.serial_number

        subject = self.subject

        issued_by = self.issued_by

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        valid_by: str | Unset = UNSET
        if not isinstance(self.valid_by, Unset):
            valid_by = self.valid_by.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "thumbprint": thumbprint,
                "isTrusted": is_trusted,
            }
        )
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if serial_number is not UNSET:
            field_dict["serialNumber"] = serial_number
        if subject is not UNSET:
            field_dict["subject"] = subject
        if issued_by is not UNSET:
            field_dict["issuedBy"] = issued_by
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_by is not UNSET:
            field_dict["validBy"] = valid_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        thumbprint = d.pop("thumbprint")

        is_trusted = d.pop("isTrusted")

        region_id = d.pop("regionId", UNSET)

        serial_number = d.pop("serialNumber", UNSET)

        subject = d.pop("subject", UNSET)

        issued_by = d.pop("issuedBy", UNSET)

        _valid_from = d.pop("validFrom", UNSET)
        valid_from: datetime.datetime | Unset
        if isinstance(_valid_from, Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.datetime.fromisoformat(_valid_from)

        _valid_by = d.pop("validBy", UNSET)
        valid_by: datetime.datetime | Unset
        if isinstance(_valid_by, Unset):
            valid_by = UNSET
        else:
            valid_by = datetime.datetime.fromisoformat(_valid_by)

        service_endpoint_certificate_model = cls(
            thumbprint=thumbprint,
            is_trusted=is_trusted,
            region_id=region_id,
            serial_number=serial_number,
            subject=subject,
            issued_by=issued_by,
            valid_from=valid_from,
            valid_by=valid_by,
        )

        service_endpoint_certificate_model.additional_properties = d
        return service_endpoint_certificate_model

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
