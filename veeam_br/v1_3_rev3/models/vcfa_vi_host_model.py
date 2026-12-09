from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VcfaViHostModel")


@_attrs_define
class VcfaViHostModel:
    """vCenter Server managed by the VMware Cloud Foundation (VCF) instance.

    Attributes:
        vi_server_name (str): vCenter Server name (FQDN).
        vi_credentials_id (UUID): ID of the credentials used to connect to the vCenter Server. To get the ID, run the
            [Get All Credentials](Credentials#operation/GetAllCreds) request.
        vcf_server_name (str): Name of the VMware Cloud Foundation Automation server to which the vCenter Server is
            added.
        port (int | Unset): Port used to communicate with the vCenter Server. If you do not specify the port when you
            edit the server, the current port is kept.
        certificate_thumbprint (str | Unset): Certificate thumbprint used to verify the vCenter Server identity.
    """

    vi_server_name: str
    vi_credentials_id: UUID
    vcf_server_name: str
    port: int | Unset = UNSET
    certificate_thumbprint: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vi_server_name = self.vi_server_name

        vi_credentials_id = str(self.vi_credentials_id)

        vcf_server_name = self.vcf_server_name

        port = self.port

        certificate_thumbprint = self.certificate_thumbprint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "viServerName": vi_server_name,
                "viCredentialsId": vi_credentials_id,
                "vcfServerName": vcf_server_name,
            }
        )
        if port is not UNSET:
            field_dict["port"] = port
        if certificate_thumbprint is not UNSET:
            field_dict["certificateThumbprint"] = certificate_thumbprint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vi_server_name = d.pop("viServerName")

        vi_credentials_id = UUID(d.pop("viCredentialsId"))

        vcf_server_name = d.pop("vcfServerName")

        port = d.pop("port", UNSET)

        certificate_thumbprint = d.pop("certificateThumbprint", UNSET)

        vcfa_vi_host_model = cls(
            vi_server_name=vi_server_name,
            vi_credentials_id=vi_credentials_id,
            vcf_server_name=vcf_server_name,
            port=port,
            certificate_thumbprint=certificate_thumbprint,
        )

        vcfa_vi_host_model.additional_properties = d
        return vcfa_vi_host_model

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
