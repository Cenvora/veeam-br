from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpBottleneckBusyPercentModel")


@_attrs_define
class CdpBottleneckBusyPercentModel:
    """Busy percentage of each CDP data processing stage at the moment the statistics were last updated.

    Attributes:
        source_network (int | None | Unset): Busy percentage of the network between the source datastore and the source
            CDP proxy. If the utilization has not been reported yet, the value is `null`.
        source_proxy (int | None | Unset): Busy percentage of the source CDP proxy (data compression and encryption). If
            the utilization has not been reported yet, the value is `null`.
        network (int | None | Unset): Busy percentage of the network between the source and target CDP proxies. If the
            utilization has not been reported yet, the value is `null`.
        target_proxy (int | None | Unset): Busy percentage of the target CDP proxy (data decryption and decompression).
            If the utilization has not been reported yet, the value is `null`.
        target_network (int | None | Unset): Busy percentage of the network between the target CDP proxy and the target
            datastore. If the utilization has not been reported yet, the value is `null`.
        target_disk (int | None | Unset): Busy percentage of the target datastore (data write). If the utilization has
            not been reported yet, the value is `null`.
    """

    source_network: int | None | Unset = UNSET
    source_proxy: int | None | Unset = UNSET
    network: int | None | Unset = UNSET
    target_proxy: int | None | Unset = UNSET
    target_network: int | None | Unset = UNSET
    target_disk: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_network: int | None | Unset
        if isinstance(self.source_network, Unset):
            source_network = UNSET
        else:
            source_network = self.source_network

        source_proxy: int | None | Unset
        if isinstance(self.source_proxy, Unset):
            source_proxy = UNSET
        else:
            source_proxy = self.source_proxy

        network: int | None | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        else:
            network = self.network

        target_proxy: int | None | Unset
        if isinstance(self.target_proxy, Unset):
            target_proxy = UNSET
        else:
            target_proxy = self.target_proxy

        target_network: int | None | Unset
        if isinstance(self.target_network, Unset):
            target_network = UNSET
        else:
            target_network = self.target_network

        target_disk: int | None | Unset
        if isinstance(self.target_disk, Unset):
            target_disk = UNSET
        else:
            target_disk = self.target_disk

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source_network is not UNSET:
            field_dict["sourceNetwork"] = source_network
        if source_proxy is not UNSET:
            field_dict["sourceProxy"] = source_proxy
        if network is not UNSET:
            field_dict["network"] = network
        if target_proxy is not UNSET:
            field_dict["targetProxy"] = target_proxy
        if target_network is not UNSET:
            field_dict["targetNetwork"] = target_network
        if target_disk is not UNSET:
            field_dict["targetDisk"] = target_disk

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_source_network(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        source_network = _parse_source_network(d.pop("sourceNetwork", UNSET))

        def _parse_source_proxy(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        source_proxy = _parse_source_proxy(d.pop("sourceProxy", UNSET))

        def _parse_network(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        def _parse_target_proxy(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_proxy = _parse_target_proxy(d.pop("targetProxy", UNSET))

        def _parse_target_network(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_network = _parse_target_network(d.pop("targetNetwork", UNSET))

        def _parse_target_disk(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_disk = _parse_target_disk(d.pop("targetDisk", UNSET))

        cdp_bottleneck_busy_percent_model = cls(
            source_network=source_network,
            source_proxy=source_proxy,
            network=network,
            target_proxy=target_proxy,
            target_network=target_network,
            target_disk=target_disk,
        )

        cdp_bottleneck_busy_percent_model.additional_properties = d
        return cdp_bottleneck_busy_percent_model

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
