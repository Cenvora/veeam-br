from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_agent_recovery_appliance_devices_order_column import (
    EAgentRecoveryApplianceDevicesOrderColumn,
)
from ..models.e_device_driver_status_type import EDeviceDriverStatusType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentRecoveryApplianceDevicesFilters")


@_attrs_define
class AgentRecoveryApplianceDevicesFilters:
    """Filters for devices of the agent recovery appliance.

    Attributes:
        skip (int | Unset): Number of devices to skip.
        limit (int | Unset): Maximum number of devices to return.
        order_column (EAgentRecoveryApplianceDevicesOrderColumn | Unset): Sorts agent recovery appliance devices by one
            of the device parameters.
        order_asc (bool | Unset): If `true`, sorts devices in ascending order by the `orderColumn` parameter. If you
            sort devices by `Status` in ascending order, the devices that require attention come first.
        name_filter (str | Unset): Filters devices by the `nameFilter` pattern. The pattern can match the friendly name
            or the name of the device. To substitute one or more characters, use the asterisk (*) character at the
            beginning, at the end or both.
        status_filter (list[EDeviceDriverStatusType] | Unset): Filters devices by their driver status.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        status_filter: list[str] | Unset = UNSET
        if not isinstance(self.status_filter, Unset):
            status_filter = []
            for status_filter_item_data in self.status_filter:
                status_filter_item = status_filter_item_data.value
                status_filter.append(status_filter_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if status_filter is not UNSET:
            field_dict["statusFilter"] = status_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EAgentRecoveryApplianceDevicesOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _status_filter = d.pop("statusFilter", UNSET)
        status_filter: list[EDeviceDriverStatusType] | Unset = UNSET
        if _status_filter is not UNSET:
            status_filter = []
            for status_filter_item_data in _status_filter:
                status_filter_item = EDeviceDriverStatusType(status_filter_item_data)

                status_filter.append(status_filter_item)

        agent_recovery_appliance_devices_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            status_filter=status_filter,
        )

        agent_recovery_appliance_devices_filters.additional_properties = d
        return agent_recovery_appliance_devices_filters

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
