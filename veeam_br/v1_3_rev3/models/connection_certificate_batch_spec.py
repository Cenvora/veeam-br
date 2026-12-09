from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.host_connection_spec import HostConnectionSpec


T = TypeVar("T", bound="ConnectionCertificateBatchSpec")


@_attrs_define
class ConnectionCertificateBatchSpec:
    """Batch of connection settings for multiple hosts.

    Attributes:
        hosts (list[HostConnectionSpec]): Array of per-host connection settings.
    """

    hosts: list[HostConnectionSpec]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hosts = []
        for hosts_item_data in self.hosts:
            hosts_item = hosts_item_data.to_dict()
            hosts.append(hosts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hosts": hosts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.host_connection_spec import HostConnectionSpec

        d = dict(src_dict)
        hosts = []
        _hosts = d.pop("hosts")
        for hosts_item_data in _hosts:
            hosts_item = HostConnectionSpec.from_dict(hosts_item_data)

            hosts.append(hosts_item)

        connection_certificate_batch_spec = cls(
            hosts=hosts,
        )

        connection_certificate_batch_spec.additional_properties = d
        return connection_certificate_batch_spec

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
