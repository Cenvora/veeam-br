from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_replica_failback_item_spec import CdpReplicaFailbackItemSpec
    from ..models.replica_failback_general_settings_spec import (
        ReplicaFailbackGeneralSettingsSpec,
    )


T = TypeVar("T", bound="CdpReplicaFailbackSpec")


@_attrs_define
class CdpReplicaFailbackSpec:
    """Settings for failback of CDP replicas.

    Attributes:
        cdp_replica_failback_items (list[CdpReplicaFailbackItemSpec]): Array of CDP replicas that you want to fail back,
            with failback settings for each replica.
        general_settings (ReplicaFailbackGeneralSettingsSpec | Unset): Settings for replica failback.
    """

    cdp_replica_failback_items: list[CdpReplicaFailbackItemSpec]
    general_settings: ReplicaFailbackGeneralSettingsSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cdp_replica_failback_items = []
        for cdp_replica_failback_items_item_data in self.cdp_replica_failback_items:
            cdp_replica_failback_items_item = (
                cdp_replica_failback_items_item_data.to_dict()
            )
            cdp_replica_failback_items.append(cdp_replica_failback_items_item)

        general_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.general_settings, Unset):
            general_settings = self.general_settings.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cdpReplicaFailbackItems": cdp_replica_failback_items,
            }
        )
        if general_settings is not UNSET:
            field_dict["generalSettings"] = general_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_replica_failback_item_spec import CdpReplicaFailbackItemSpec
        from ..models.replica_failback_general_settings_spec import (
            ReplicaFailbackGeneralSettingsSpec,
        )

        d = dict(src_dict)
        cdp_replica_failback_items = []
        _cdp_replica_failback_items = d.pop("cdpReplicaFailbackItems")
        for cdp_replica_failback_items_item_data in _cdp_replica_failback_items:
            cdp_replica_failback_items_item = CdpReplicaFailbackItemSpec.from_dict(
                cdp_replica_failback_items_item_data
            )

            cdp_replica_failback_items.append(cdp_replica_failback_items_item)

        _general_settings = d.pop("generalSettings", UNSET)
        general_settings: ReplicaFailbackGeneralSettingsSpec | Unset
        if isinstance(_general_settings, Unset):
            general_settings = UNSET
        else:
            general_settings = ReplicaFailbackGeneralSettingsSpec.from_dict(
                _general_settings
            )

        cdp_replica_failback_spec = cls(
            cdp_replica_failback_items=cdp_replica_failback_items,
            general_settings=general_settings,
        )

        cdp_replica_failback_spec.additional_properties = d
        return cdp_replica_failback_spec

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
