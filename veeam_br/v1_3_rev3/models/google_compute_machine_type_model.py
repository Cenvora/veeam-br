from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoogleComputeMachineTypeModel")


@_attrs_define
class GoogleComputeMachineTypeModel:
    """Google Compute Engine machine type with its compute characteristics.

    Attributes:
        name (str | Unset): Machine type name, for example, `n2-standard-4`.
        v_cpu_count (int | Unset): Number of virtual CPUs.
        memory_mb (int | Unset): Amount of memory, in MB.
    """

    name: str | Unset = UNSET
    v_cpu_count: int | Unset = UNSET
    memory_mb: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        v_cpu_count = self.v_cpu_count

        memory_mb = self.memory_mb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if v_cpu_count is not UNSET:
            field_dict["vCpuCount"] = v_cpu_count
        if memory_mb is not UNSET:
            field_dict["memoryMb"] = memory_mb

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        v_cpu_count = d.pop("vCpuCount", UNSET)

        memory_mb = d.pop("memoryMb", UNSET)

        google_compute_machine_type_model = cls(
            name=name,
            v_cpu_count=v_cpu_count,
            memory_mb=memory_mb,
        )

        google_compute_machine_type_model.additional_properties = d
        return google_compute_machine_type_model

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
