from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.google_compute_machine_type_model import GoogleComputeMachineTypeModel
    from ..models.google_vpc_browser_model import GoogleVPCBrowserModel


T = TypeVar("T", bound="GoogleComputeRegionBrowserModel")


@_attrs_define
class GoogleComputeRegionBrowserModel:
    """Google Compute Engine region.

    Attributes:
        region_id (str | Unset): ID of a region where the compute resources are located.
        vpcs (list[GoogleVPCBrowserModel] | Unset): Array of VPC networks.
        machine_types (list[GoogleComputeMachineTypeModel] | Unset): Array of machine types.
    """

    region_id: str | Unset = UNSET
    vpcs: list[GoogleVPCBrowserModel] | Unset = UNSET
    machine_types: list[GoogleComputeMachineTypeModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region_id = self.region_id

        vpcs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vpcs, Unset):
            vpcs = []
            for vpcs_item_data in self.vpcs:
                vpcs_item = vpcs_item_data.to_dict()
                vpcs.append(vpcs_item)

        machine_types: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.machine_types, Unset):
            machine_types = []
            for machine_types_item_data in self.machine_types:
                machine_types_item = machine_types_item_data.to_dict()
                machine_types.append(machine_types_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if vpcs is not UNSET:
            field_dict["vpcs"] = vpcs
        if machine_types is not UNSET:
            field_dict["machineTypes"] = machine_types

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.google_compute_machine_type_model import (
            GoogleComputeMachineTypeModel,
        )
        from ..models.google_vpc_browser_model import GoogleVPCBrowserModel

        d = dict(src_dict)
        region_id = d.pop("regionId", UNSET)

        _vpcs = d.pop("vpcs", UNSET)
        vpcs: list[GoogleVPCBrowserModel] | Unset = UNSET
        if _vpcs is not UNSET:
            vpcs = []
            for vpcs_item_data in _vpcs:
                vpcs_item = GoogleVPCBrowserModel.from_dict(vpcs_item_data)

                vpcs.append(vpcs_item)

        _machine_types = d.pop("machineTypes", UNSET)
        machine_types: list[GoogleComputeMachineTypeModel] | Unset = UNSET
        if _machine_types is not UNSET:
            machine_types = []
            for machine_types_item_data in _machine_types:
                machine_types_item = GoogleComputeMachineTypeModel.from_dict(
                    machine_types_item_data
                )

                machine_types.append(machine_types_item)

        google_compute_region_browser_model = cls(
            region_id=region_id,
            vpcs=vpcs,
            machine_types=machine_types,
        )

        google_compute_region_browser_model.additional_properties = d
        return google_compute_region_browser_model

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
