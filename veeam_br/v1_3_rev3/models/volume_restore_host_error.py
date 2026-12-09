from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.volume_restore_host_error_code import VolumeRestoreHostErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="VolumeRestoreHostError")


@_attrs_define
class VolumeRestoreHostError:
    """Host rejected when the volume restore started.

    Attributes:
        disk_management_session_id (UUID): Disk management session ID of the rejected host, as passed in the request.
        error_code (VolumeRestoreHostErrorCode): Reason why a single host was rejected during the volume restore start.
        message (str | Unset): Reason for the rejection of the host.
    """

    disk_management_session_id: UUID
    error_code: VolumeRestoreHostErrorCode
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disk_management_session_id = str(self.disk_management_session_id)

        error_code = self.error_code.value

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "diskManagementSessionId": disk_management_session_id,
                "errorCode": error_code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        disk_management_session_id = UUID(d.pop("diskManagementSessionId"))

        error_code = VolumeRestoreHostErrorCode(d.pop("errorCode"))

        message = d.pop("message", UNSET)

        volume_restore_host_error = cls(
            disk_management_session_id=disk_management_session_id,
            error_code=error_code,
            message=message,
        )

        volume_restore_host_error.additional_properties = d
        return volume_restore_host_error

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
