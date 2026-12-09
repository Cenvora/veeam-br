from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentRecoveryApplianceDriverUploadSessionModel")


@_attrs_define
class AgentRecoveryApplianceDriverUploadSessionModel:
    """State of a driver package upload session for an agent recovery appliance.

    Attributes:
        is_alive (bool): If `true`, the driver package upload session is still alive. If `false`, the session has
            already been removed or has expired, and you must upload the package again.
    """

    is_alive: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_alive = self.is_alive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isAlive": is_alive,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_alive = d.pop("isAlive")

        agent_recovery_appliance_driver_upload_session_model = cls(
            is_alive=is_alive,
        )

        agent_recovery_appliance_driver_upload_session_model.additional_properties = d
        return agent_recovery_appliance_driver_upload_session_model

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
