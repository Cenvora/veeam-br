from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_credentials_storage_type import ECredentialsStorageType
from ..models.e_managed_server_type import EManagedServerType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.managed_host_ports_model import ManagedHostPortsModel


T = TypeVar("T", bound="SCVMMSpec")


@_attrs_define
class SCVMMSpec:
    """Settings for Microsoft Hyper-V SCVMM server.

    Attributes:
        name (str): Full DNS name or IP address of the server. For Red Hat OpenStack and Virtuozzo servers, specify the
            Keystone endpoint URL.
        description (str): Description of the server.
        type_ (EManagedServerType): Type of the server.
        credentials_id (UUID): ID of the credentials used to connect to the server. To get the ID, run the [Get All
            Credentials](Credentials#operation/GetAllCreds) request.
        credentials_storage_type (ECredentialsStorageType | Unset): Credentials type used to connect to the server.
        add_all_servers (bool | Unset): If `true`, all Microsoft Hyper-V hosts and clusters managed by the SCVMM server
            will be added to the backup infrastructure.
        network_settings (ManagedHostPortsModel | Unset): Veeam Backup & Replication components installed on the server
            and ports used by the components.
    """

    name: str
    description: str
    type_: EManagedServerType
    credentials_id: UUID
    credentials_storage_type: ECredentialsStorageType | Unset = UNSET
    add_all_servers: bool | Unset = UNSET
    network_settings: ManagedHostPortsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        type_ = self.type_.value

        credentials_id = str(self.credentials_id)

        credentials_storage_type: str | Unset = UNSET
        if not isinstance(self.credentials_storage_type, Unset):
            credentials_storage_type = self.credentials_storage_type.value

        add_all_servers = self.add_all_servers

        network_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_settings, Unset):
            network_settings = self.network_settings.to_dict()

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
        if credentials_storage_type is not UNSET:
            field_dict["credentialsStorageType"] = credentials_storage_type
        if add_all_servers is not UNSET:
            field_dict["addAllServers"] = add_all_servers
        if network_settings is not UNSET:
            field_dict["networkSettings"] = network_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.managed_host_ports_model import ManagedHostPortsModel

        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        type_ = EManagedServerType(d.pop("type"))

        credentials_id = UUID(d.pop("credentialsId"))

        _credentials_storage_type = d.pop("credentialsStorageType", UNSET)
        credentials_storage_type: ECredentialsStorageType | Unset
        if isinstance(_credentials_storage_type, Unset):
            credentials_storage_type = UNSET
        else:
            credentials_storage_type = ECredentialsStorageType(
                _credentials_storage_type
            )

        add_all_servers = d.pop("addAllServers", UNSET)

        _network_settings = d.pop("networkSettings", UNSET)
        network_settings: ManagedHostPortsModel | Unset
        if isinstance(_network_settings, Unset):
            network_settings = UNSET
        else:
            network_settings = ManagedHostPortsModel.from_dict(_network_settings)

        scvmm_spec = cls(
            name=name,
            description=description,
            type_=type_,
            credentials_id=credentials_id,
            credentials_storage_type=credentials_storage_type,
            add_all_servers=add_all_servers,
            network_settings=network_settings,
        )

        scvmm_spec.additional_properties = d
        return scvmm_spec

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
