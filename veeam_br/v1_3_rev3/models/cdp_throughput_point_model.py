from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="CdpThroughputPointModel")


@_attrs_define
class CdpThroughputPointModel:
    """Amount of data processed within a single throughput time bucket.

    Attributes:
        time (datetime.datetime): UTC start time of the time bucket.
        read_size (int): Amount of data read from the source within the time bucket, in bytes.
        transferred_size (int): Amount of data transferred to the target within the time bucket, in bytes.
    """

    time: datetime.datetime
    read_size: int
    transferred_size: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        time = self.time.isoformat()

        read_size = self.read_size

        transferred_size = self.transferred_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "time": time,
                "readSize": read_size,
                "transferredSize": transferred_size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        time = isoparse(d.pop("time"))

        read_size = d.pop("readSize")

        transferred_size = d.pop("transferredSize")

        cdp_throughput_point_model = cls(
            time=time,
            read_size=read_size,
            transferred_size=transferred_size,
        )

        cdp_throughput_point_model.additional_properties = d
        return cdp_throughput_point_model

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
