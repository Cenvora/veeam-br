from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

T = TypeVar("T", bound="JobSourcesSizeCalculationSpec")


@_attrs_define
class JobSourcesSizeCalculationSpec:
    """Settings for calculating the size of objects added to a job.

    Attributes:
        type_ (EJobType): Type of the job.
        reset_cache (bool | Unset): If `true`, cached sizes of the objects are discarded and the objects are calculated
            again. Default: False.
    """

    type_: EJobType
    reset_cache: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        reset_cache = self.reset_cache

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if reset_cache is not UNSET:
            field_dict["resetCache"] = reset_cache

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = EJobType(d.pop("type"))

        reset_cache = d.pop("resetCache", UNSET)

        job_sources_size_calculation_spec = cls(
            type_=type_,
            reset_cache=reset_cache,
        )

        job_sources_size_calculation_spec.additional_properties = d
        return job_sources_size_calculation_spec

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
