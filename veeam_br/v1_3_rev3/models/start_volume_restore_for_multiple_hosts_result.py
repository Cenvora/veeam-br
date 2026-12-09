from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.session_model import SessionModel
    from ..models.volume_restore_host_error import VolumeRestoreHostError


T = TypeVar("T", bound="StartVolumeRestoreForMultipleHostsResult")


@_attrs_define
class StartVolumeRestoreForMultipleHostsResult:
    """Result of starting a volume restore operation for multiple hosts.

    Attributes:
        host_errors (list[VolumeRestoreHostError]): Array of hosts that were rejected during validation and are not part
            of the started session. The array is empty if all hosts are accepted.
        session (SessionModel | Unset): Session settings.
    """

    host_errors: list[VolumeRestoreHostError]
    session: SessionModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host_errors = []
        for host_errors_item_data in self.host_errors:
            host_errors_item = host_errors_item_data.to_dict()
            host_errors.append(host_errors_item)

        session: dict[str, Any] | Unset = UNSET
        if not isinstance(self.session, Unset):
            session = self.session.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hostErrors": host_errors,
            }
        )
        if session is not UNSET:
            field_dict["session"] = session

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.session_model import SessionModel
        from ..models.volume_restore_host_error import VolumeRestoreHostError

        d = dict(src_dict)
        host_errors = []
        _host_errors = d.pop("hostErrors")
        for host_errors_item_data in _host_errors:
            host_errors_item = VolumeRestoreHostError.from_dict(host_errors_item_data)

            host_errors.append(host_errors_item)

        _session = d.pop("session", UNSET)
        session: SessionModel | Unset
        if isinstance(_session, Unset):
            session = UNSET
        else:
            session = SessionModel.from_dict(_session)

        start_volume_restore_for_multiple_hosts_result = cls(
            host_errors=host_errors,
            session=session,
        )

        start_volume_restore_for_multiple_hosts_result.additional_properties = d
        return start_volume_restore_for_multiple_hosts_result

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
