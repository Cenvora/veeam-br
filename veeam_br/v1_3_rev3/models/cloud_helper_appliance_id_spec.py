from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CloudHelperApplianceIdSpec")


@_attrs_define
class CloudHelperApplianceIdSpec:
    """Linux-based helper appliance IDs.

    Attributes:
        appliance_ids (list[UUID]): Array of helper appliance IDs. To get the IDs, run the [Get All Helper
            Appliances](Credentials#operation/GetAllCredsHelperAppliancesWithFiltering) request.
    """

    appliance_ids: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appliance_ids = []
        for appliance_ids_item_data in self.appliance_ids:
            appliance_ids_item = str(appliance_ids_item_data)
            appliance_ids.append(appliance_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applianceIds": appliance_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        appliance_ids = []
        _appliance_ids = d.pop("applianceIds")
        for appliance_ids_item_data in _appliance_ids:
            appliance_ids_item = UUID(appliance_ids_item_data)

            appliance_ids.append(appliance_ids_item)

        cloud_helper_appliance_id_spec = cls(
            appliance_ids=appliance_ids,
        )

        cloud_helper_appliance_id_spec.additional_properties = d
        return cloud_helper_appliance_id_spec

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
