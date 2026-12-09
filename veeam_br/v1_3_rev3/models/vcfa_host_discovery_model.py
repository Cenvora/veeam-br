from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VcfaHostDiscoveryModel")


@_attrs_define
class VcfaHostDiscoveryModel:
    """Overview of a vCenter Server managed by a VMware Cloud Foundation instance.

    Attributes:
        vi_server_name (str): vCenter Server name (FQDN).
        port (int | Unset): vCenter Server endpoint port, as reported by the VMware Cloud Foundation instance. The
            response does not contain the property if the instance does not report the vCenter Server endpoint URL.
        domain_name (str | Unset): Name of the VCF workload domain the vCenter Server belongs to.
        version (str | Unset): vCenter Server version.
        status (str | Unset): vCenter Server status as reported by the VMware Cloud Foundation instance.
        already_registered (bool | Unset): If `true`, a vCenter Server with this name is already registered as a managed
            server in Veeam Backup & Replication.
        vi_credentials_id (UUID | Unset): ID of the credentials record that Veeam Backup & Replication uses to connect
            to the already registered vCenter Server. The response contains the property only if `alreadyRegistered` is
            `true`.
        vc_instance_id (str | Unset): vCenter Server vSphere instance UUID (`ServiceContent.about.instanceUuid`), as
            reported by the VMware Cloud Foundation instance. The response may not contain the property if the instance does
            not report the UUID.
    """

    vi_server_name: str
    port: int | Unset = UNSET
    domain_name: str | Unset = UNSET
    version: str | Unset = UNSET
    status: str | Unset = UNSET
    already_registered: bool | Unset = UNSET
    vi_credentials_id: UUID | Unset = UNSET
    vc_instance_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vi_server_name = self.vi_server_name

        port = self.port

        domain_name = self.domain_name

        version = self.version

        status = self.status

        already_registered = self.already_registered

        vi_credentials_id: str | Unset = UNSET
        if not isinstance(self.vi_credentials_id, Unset):
            vi_credentials_id = str(self.vi_credentials_id)

        vc_instance_id = self.vc_instance_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "viServerName": vi_server_name,
            }
        )
        if port is not UNSET:
            field_dict["port"] = port
        if domain_name is not UNSET:
            field_dict["domainName"] = domain_name
        if version is not UNSET:
            field_dict["version"] = version
        if status is not UNSET:
            field_dict["status"] = status
        if already_registered is not UNSET:
            field_dict["alreadyRegistered"] = already_registered
        if vi_credentials_id is not UNSET:
            field_dict["viCredentialsId"] = vi_credentials_id
        if vc_instance_id is not UNSET:
            field_dict["vcInstanceId"] = vc_instance_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        vi_server_name = d.pop("viServerName")

        port = d.pop("port", UNSET)

        domain_name = d.pop("domainName", UNSET)

        version = d.pop("version", UNSET)

        status = d.pop("status", UNSET)

        already_registered = d.pop("alreadyRegistered", UNSET)

        _vi_credentials_id = d.pop("viCredentialsId", UNSET)
        vi_credentials_id: UUID | Unset
        if isinstance(_vi_credentials_id, Unset):
            vi_credentials_id = UNSET
        else:
            vi_credentials_id = UUID(_vi_credentials_id)

        vc_instance_id = d.pop("vcInstanceId", UNSET)

        vcfa_host_discovery_model = cls(
            vi_server_name=vi_server_name,
            port=port,
            domain_name=domain_name,
            version=version,
            status=status,
            already_registered=already_registered,
            vi_credentials_id=vi_credentials_id,
            vc_instance_id=vc_instance_id,
        )

        vcfa_host_discovery_model.additional_properties = d
        return vcfa_host_discovery_model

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
