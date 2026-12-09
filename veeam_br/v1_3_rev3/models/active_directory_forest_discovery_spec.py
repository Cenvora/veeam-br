from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestDiscoverySpec")


@_attrs_define
class ActiveDirectoryForestDiscoverySpec:
    """Settings for discovery of an Active Directory forest. If you confirm an untrusted domain controller certificate,
    Veeam Backup & Replication saves the certificate authorities of the forest. Otherwise, the request does not save any
    data.

        Attributes:
            server_name (str): Full DNS name of any domain controller in the forest.
            credentials_id (UUID): ID of a standard credentials record used to connect to the domain controller. To get the
                ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            certificate_thumbprint (str | Unset): Thumbprint of the TLS certificate of the domain controller that the user
                confirmed. Required if the backup server does not trust the certificate yet. If you omit the thumbprint in this
                case, the request fails. To get the certificate, run the [Get Microsoft Active Directory Domain Controller
                Certificate](Inventory-Browser#operation/GetActiveDirectoryForestCertificate) request.
            dc_object_guids (list[UUID] | Unset): Array of Active Directory objectGUIDs (`dcObjectGuid`) of the domain
                controllers for which you want to discover mappings. Veeam Backup & Replication reads the entire forest topology
                but suggests mappings only for the specified domain controllers. If you omit the property, Veeam Backup &
                Replication discovers mappings for all domain controllers of the forest.
    """

    server_name: str
    credentials_id: UUID
    certificate_thumbprint: str | Unset = UNSET
    dc_object_guids: list[UUID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_name = self.server_name

        credentials_id = str(self.credentials_id)

        certificate_thumbprint = self.certificate_thumbprint

        dc_object_guids: list[str] | Unset = UNSET
        if not isinstance(self.dc_object_guids, Unset):
            dc_object_guids = []
            for dc_object_guids_item_data in self.dc_object_guids:
                dc_object_guids_item = str(dc_object_guids_item_data)
                dc_object_guids.append(dc_object_guids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "serverName": server_name,
                "credentialsId": credentials_id,
            }
        )
        if certificate_thumbprint is not UNSET:
            field_dict["certificateThumbprint"] = certificate_thumbprint
        if dc_object_guids is not UNSET:
            field_dict["dcObjectGuids"] = dc_object_guids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        server_name = d.pop("serverName")

        credentials_id = UUID(d.pop("credentialsId"))

        certificate_thumbprint = d.pop("certificateThumbprint", UNSET)

        _dc_object_guids = d.pop("dcObjectGuids", UNSET)
        dc_object_guids: list[UUID] | Unset = UNSET
        if _dc_object_guids is not UNSET:
            dc_object_guids = []
            for dc_object_guids_item_data in _dc_object_guids:
                dc_object_guids_item = UUID(dc_object_guids_item_data)

                dc_object_guids.append(dc_object_guids_item)

        active_directory_forest_discovery_spec = cls(
            server_name=server_name,
            credentials_id=credentials_id,
            certificate_thumbprint=certificate_thumbprint,
            dc_object_guids=dc_object_guids,
        )

        active_directory_forest_discovery_spec.additional_properties = d
        return active_directory_forest_discovery_spec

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
