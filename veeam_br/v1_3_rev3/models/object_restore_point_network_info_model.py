from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.common_meta_info import CommonMetaInfo


T = TypeVar("T", bound="ObjectRestorePointNetworkInfoModel")


@_attrs_define
class ObjectRestorePointNetworkInfoModel:
    """Details on backup object network interfaces.

    Attributes:
        id (str): ID of the network interface.
        name (str): Name of the network interface.
        additional_info (list[CommonMetaInfo] | Unset): Additional information about the network record.
    """

    id: str
    name: str
    additional_info: list[CommonMetaInfo] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        additional_info: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.additional_info, Unset):
            additional_info = []
            for additional_info_item_data in self.additional_info:
                additional_info_item = additional_info_item_data.to_dict()
                additional_info.append(additional_info_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if additional_info is not UNSET:
            field_dict["additionalInfo"] = additional_info

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.common_meta_info import CommonMetaInfo

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        _additional_info = d.pop("additionalInfo", UNSET)
        additional_info: list[CommonMetaInfo] | Unset = UNSET
        if _additional_info is not UNSET:
            additional_info = []
            for additional_info_item_data in _additional_info:
                additional_info_item = CommonMetaInfo.from_dict(
                    additional_info_item_data
                )

                additional_info.append(additional_info_item)

        object_restore_point_network_info_model = cls(
            id=id,
            name=name,
            additional_info=additional_info,
        )

        object_restore_point_network_info_model.additional_properties = d
        return object_restore_point_network_info_model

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
