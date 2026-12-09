from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_backup_cache_size_unit import EBackupCacheSizeUnit
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpProxyCacheSettingsModel")


@_attrs_define
class CdpProxyCacheSettingsModel:
    """Cache settings of the CDP proxy. If you omit the settings when you edit a CDP proxy, the current cache settings are
    kept.

        Attributes:
            path (str | Unset): Path to the cache folder on the CDP proxy server.
            max_size (int | Unset): Maximum size of the source cache, in the units specified in the `sizeUnit` property.
            size_unit (EBackupCacheSizeUnit | Unset): Unit for backup cache size.
    """

    path: str | Unset = UNSET
    max_size: int | Unset = UNSET
    size_unit: EBackupCacheSizeUnit | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        max_size = self.max_size

        size_unit: str | Unset = UNSET
        if not isinstance(self.size_unit, Unset):
            size_unit = self.size_unit.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if max_size is not UNSET:
            field_dict["maxSize"] = max_size
        if size_unit is not UNSET:
            field_dict["sizeUnit"] = size_unit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path", UNSET)

        max_size = d.pop("maxSize", UNSET)

        _size_unit = d.pop("sizeUnit", UNSET)
        size_unit: EBackupCacheSizeUnit | Unset
        if isinstance(_size_unit, Unset):
            size_unit = UNSET
        else:
            size_unit = EBackupCacheSizeUnit(_size_unit)

        cdp_proxy_cache_settings_model = cls(
            path=path,
            max_size=max_size,
            size_unit=size_unit,
        )

        cdp_proxy_cache_settings_model.additional_properties = d
        return cdp_proxy_cache_settings_model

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
