from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpProxyServerSettingsModel")


@_attrs_define
class CdpProxyServerSettingsModel:
    """Server settings of the CDP proxy.

    Attributes:
        host_id (UUID): ID of the server that acts as the CDP proxy. To get the ID, run the [Get All Servers](Managed-
            Servers#operation/GetAllManagedServers) request.
        host_name (str | Unset): Name of the server that acts as the CDP proxy.
        host_traffic_port (int | Unset): Port that the CDP proxy uses on the source side to transfer data. The default
            port is 33032. You can specify a port from 33032 to 33039. If you omit the property when you edit a CDP proxy,
            the current value is kept.
        daemon_traffic_port (int | Unset): Port that the CDP proxy uses on the target side to transfer data. The default
            port is 33033. If you omit the property when you edit a CDP proxy, the current value is kept.
    """

    host_id: UUID
    host_name: str | Unset = UNSET
    host_traffic_port: int | Unset = UNSET
    daemon_traffic_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host_id = str(self.host_id)

        host_name = self.host_name

        host_traffic_port = self.host_traffic_port

        daemon_traffic_port = self.daemon_traffic_port

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hostId": host_id,
            }
        )
        if host_name is not UNSET:
            field_dict["hostName"] = host_name
        if host_traffic_port is not UNSET:
            field_dict["hostTrafficPort"] = host_traffic_port
        if daemon_traffic_port is not UNSET:
            field_dict["daemonTrafficPort"] = daemon_traffic_port

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        host_id = UUID(d.pop("hostId"))

        host_name = d.pop("hostName", UNSET)

        host_traffic_port = d.pop("hostTrafficPort", UNSET)

        daemon_traffic_port = d.pop("daemonTrafficPort", UNSET)

        cdp_proxy_server_settings_model = cls(
            host_id=host_id,
            host_name=host_name,
            host_traffic_port=host_traffic_port,
            daemon_traffic_port=daemon_traffic_port,
        )

        cdp_proxy_server_settings_model.additional_properties = d
        return cdp_proxy_server_settings_model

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
