from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_device_driver_status_type import EDeviceDriverStatusType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentRecoveryApplianceDeviceModel")


@_attrs_define
class AgentRecoveryApplianceDeviceModel:
    """Device enumerated on an agent recovery appliance.

    Attributes:
        id (UUID): Device ID.
        hardware_id (str): Hardware ID of the device.
        device_type (str): Device type (setup class name, for example `NET` or `HDC`).
        status (EDeviceDriverStatusType): Driver status of a device enumerated on an agent recovery appliance.

            | Enum Value | Description |
            |---|---|
            | Installed | The device is working, and a driver is installed. |
            | DriverAvailable | Known device without a working driver. A matching driver is available and can be installed.
            |
            | DriverMissing | Known device without a working driver. No matching driver is available. |
            | UnknownWithDriver | Unknown device. A matching driver is available. |
            | Unknown | Unknown device. No matching driver is available. |
        device_name (str | Unset): Device name as reported by the system.
        friendly_name (str | Unset): Friendly name of the device.
        compatible_id (list[str] | Unset): Compatible hardware IDs of the device.
    """

    id: UUID
    hardware_id: str
    device_type: str
    status: EDeviceDriverStatusType
    device_name: str | Unset = UNSET
    friendly_name: str | Unset = UNSET
    compatible_id: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        hardware_id = self.hardware_id

        device_type = self.device_type

        status = self.status.value

        device_name = self.device_name

        friendly_name = self.friendly_name

        compatible_id: list[str] | Unset = UNSET
        if not isinstance(self.compatible_id, Unset):
            compatible_id = self.compatible_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "hardwareId": hardware_id,
                "deviceType": device_type,
                "status": status,
            }
        )
        if device_name is not UNSET:
            field_dict["deviceName"] = device_name
        if friendly_name is not UNSET:
            field_dict["friendlyName"] = friendly_name
        if compatible_id is not UNSET:
            field_dict["compatibleId"] = compatible_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        hardware_id = d.pop("hardwareId")

        device_type = d.pop("deviceType")

        status = EDeviceDriverStatusType(d.pop("status"))

        device_name = d.pop("deviceName", UNSET)

        friendly_name = d.pop("friendlyName", UNSET)

        compatible_id = cast(list[str], d.pop("compatibleId", UNSET))

        agent_recovery_appliance_device_model = cls(
            id=id,
            hardware_id=hardware_id,
            device_type=device_type,
            status=status,
            device_name=device_name,
            friendly_name=friendly_name,
            compatible_id=compatible_id,
        )

        agent_recovery_appliance_device_model.additional_properties = d
        return agent_recovery_appliance_device_model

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
