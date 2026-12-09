from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_proxy_type import EProxyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_proxy_cache_settings_model import CdpProxyCacheSettingsModel
    from ..models.cdp_proxy_server_settings_model import CdpProxyServerSettingsModel


T = TypeVar("T", bound="CdpProxySpec")


@_attrs_define
class CdpProxySpec:
    """Settings for the CDP proxy.

    Attributes:
        description (str): Description of the backup proxy.
        type_ (EProxyType): Type of backup proxy.
        server (CdpProxyServerSettingsModel): Server settings of the CDP proxy.
        cache (CdpProxyCacheSettingsModel | Unset): Cache settings of the CDP proxy. If you omit the settings when you
            edit a CDP proxy, the current cache settings are kept.
    """

    description: str
    type_: EProxyType
    server: CdpProxyServerSettingsModel
    cache: CdpProxyCacheSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        type_ = self.type_.value

        server = self.server.to_dict()

        cache: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cache, Unset):
            cache = self.cache.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "type": type_,
                "server": server,
            }
        )
        if cache is not UNSET:
            field_dict["cache"] = cache

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cdp_proxy_cache_settings_model import CdpProxyCacheSettingsModel
        from ..models.cdp_proxy_server_settings_model import CdpProxyServerSettingsModel

        d = dict(src_dict)
        description = d.pop("description")

        type_ = EProxyType(d.pop("type"))

        server = CdpProxyServerSettingsModel.from_dict(d.pop("server"))

        _cache = d.pop("cache", UNSET)
        cache: CdpProxyCacheSettingsModel | Unset
        if isinstance(_cache, Unset):
            cache = UNSET
        else:
            cache = CdpProxyCacheSettingsModel.from_dict(_cache)

        cdp_proxy_spec = cls(
            description=description,
            type_=type_,
            server=server,
            cache=cache,
        )

        cdp_proxy_spec.additional_properties = d
        return cdp_proxy_spec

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
