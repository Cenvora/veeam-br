from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_recovery_appliance_device_model import (
        AgentRecoveryApplianceDeviceModel,
    )
    from ..models.pagination_result import PaginationResult


T = TypeVar("T", bound="AgentRecoveryApplianceDevicesResult")


@_attrs_define
class AgentRecoveryApplianceDevicesResult:
    """Details on devices of an agent recovery appliance.

    Attributes:
        data (list[AgentRecoveryApplianceDeviceModel]): Array of agent recovery appliance devices.
        pagination (PaginationResult): Pagination settings.
        inject_drivers (bool): If `true`, Veeam Backup & Replication injects drivers during volume restore to the agent
            recovery appliance.
    """

    data: list[AgentRecoveryApplianceDeviceModel]
    pagination: PaginationResult
    inject_drivers: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        pagination = self.pagination.to_dict()

        inject_drivers = self.inject_drivers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "pagination": pagination,
                "injectDrivers": inject_drivers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_recovery_appliance_device_model import (
            AgentRecoveryApplianceDeviceModel,
        )
        from ..models.pagination_result import PaginationResult

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = AgentRecoveryApplianceDeviceModel.from_dict(data_item_data)

            data.append(data_item)

        pagination = PaginationResult.from_dict(d.pop("pagination"))

        inject_drivers = d.pop("injectDrivers")

        agent_recovery_appliance_devices_result = cls(
            data=data,
            pagination=pagination,
            inject_drivers=inject_drivers,
        )

        agent_recovery_appliance_devices_result.additional_properties = d
        return agent_recovery_appliance_devices_result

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
