from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.disk_mapping_context import DiskMappingContext


T = TypeVar("T", bound="VolumeRestoreHostSpec")


@_attrs_define
class VolumeRestoreHostSpec:
    """Volume restore settings for a host.

    Attributes:
        disk_management_session_id (UUID): Disk management session ID that identifies the host to restore. To get the
            ID, run the [Initialize Disk Management](DiskManagement#operation/DiskManagementInit) request.
        disk_mapping_context (DiskMappingContext): Disk mapping context.
    """

    disk_management_session_id: UUID
    disk_mapping_context: DiskMappingContext
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disk_management_session_id = str(self.disk_management_session_id)

        disk_mapping_context = self.disk_mapping_context.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "diskManagementSessionId": disk_management_session_id,
                "diskMappingContext": disk_mapping_context,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.disk_mapping_context import DiskMappingContext

        d = dict(src_dict)
        disk_management_session_id = UUID(d.pop("diskManagementSessionId"))

        disk_mapping_context = DiskMappingContext.from_dict(d.pop("diskMappingContext"))

        volume_restore_host_spec = cls(
            disk_management_session_id=disk_management_session_id,
            disk_mapping_context=disk_mapping_context,
        )

        volume_restore_host_spec.additional_properties = d
        return volume_restore_host_spec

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
