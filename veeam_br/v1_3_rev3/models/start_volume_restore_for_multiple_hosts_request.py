from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.volume_restore_host_spec import VolumeRestoreHostSpec


T = TypeVar("T", bound="StartVolumeRestoreForMultipleHostsRequest")


@_attrs_define
class StartVolumeRestoreForMultipleHostsRequest:
    """Settings for starting a volume restore for multiple hosts in one session.

    Attributes:
        hosts (list[VolumeRestoreHostSpec]): Array of volume restore settings, one item for each host. Veeam Backup &
            Replication validates each host separately.
        reason (str | Unset): Reason for starting the volume restore operation. Applies to the whole operation.
    """

    hosts: list[VolumeRestoreHostSpec]
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hosts = []
        for hosts_item_data in self.hosts:
            hosts_item = hosts_item_data.to_dict()
            hosts.append(hosts_item)

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hosts": hosts,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.volume_restore_host_spec import VolumeRestoreHostSpec

        d = dict(src_dict)
        hosts = []
        _hosts = d.pop("hosts")
        for hosts_item_data in _hosts:
            hosts_item = VolumeRestoreHostSpec.from_dict(hosts_item_data)

            hosts.append(hosts_item)

        reason = d.pop("reason", UNSET)

        start_volume_restore_for_multiple_hosts_request = cls(
            hosts=hosts,
            reason=reason,
        )

        start_volume_restore_for_multiple_hosts_request.additional_properties = d
        return start_volume_restore_for_multiple_hosts_request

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
