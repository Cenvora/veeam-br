from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_source_size_state import EJobSourceSizeState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="JobSourceSizeModel")


@_attrs_define
class JobSourceSizeModel:
    """Size of an object added to a job.

    Attributes:
        object_ (InventoryObjectModel): Inventory object properties.
        state (EJobSourceSizeState): State of the object size calculation.
        size (int | Unset): Size of the object, in bytes. For a VM container, the size is the sum of sizes of all VMs in
            the container that are not excluded from the job. Only the disks that are processed by the job are counted.
    """

    object_: InventoryObjectModel
    state: EJobSourceSizeState
    size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        state = self.state.value

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "state": state,
            }
        )
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        object_ = InventoryObjectModel.from_dict(d.pop("object"))

        state = EJobSourceSizeState(d.pop("state"))

        size = d.pop("size", UNSET)

        job_source_size_model = cls(
            object_=object_,
            state=state,
            size=size,
        )

        job_source_size_model.additional_properties = d
        return job_source_size_model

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
