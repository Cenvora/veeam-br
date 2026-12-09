from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_flr_item_state_type import EFlrItemStateType
from ..models.e_flr_item_type import EFlrItemType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UnstructuredDataFlrBrowseItemModel")


@_attrs_define
class UnstructuredDataFlrBrowseItemModel:
    """Unstructured data item.

    Attributes:
        name (str): Display name of the item.
        type_ (EFlrItemType): Item type.
        size (int): Item size in bytes.
        item_state (EFlrItemStateType): Item state.
        versions_count (int): Number of item versions.
        location (str | Unset): Item path.
        creation_date (datetime.datetime | Unset): Date and time when the item was created.
        modified_date (datetime.datetime | Unset): Date and time when the item was last modified.
    """

    name: str
    type_: EFlrItemType
    size: int
    item_state: EFlrItemStateType
    versions_count: int
    location: str | Unset = UNSET
    creation_date: datetime.datetime | Unset = UNSET
    modified_date: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        size = self.size

        item_state = self.item_state.value

        versions_count = self.versions_count

        location = self.location

        creation_date: str | Unset = UNSET
        if not isinstance(self.creation_date, Unset):
            creation_date = self.creation_date.isoformat()

        modified_date: str | Unset = UNSET
        if not isinstance(self.modified_date, Unset):
            modified_date = self.modified_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "size": size,
                "itemState": item_state,
                "versionsCount": versions_count,
            }
        )
        if location is not UNSET:
            field_dict["location"] = location
        if creation_date is not UNSET:
            field_dict["creationDate"] = creation_date
        if modified_date is not UNSET:
            field_dict["modifiedDate"] = modified_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = EFlrItemType(d.pop("type"))

        size = d.pop("size")

        item_state = EFlrItemStateType(d.pop("itemState"))

        versions_count = d.pop("versionsCount")

        location = d.pop("location", UNSET)

        _creation_date = d.pop("creationDate", UNSET)
        creation_date: datetime.datetime | Unset
        if isinstance(_creation_date, Unset):
            creation_date = UNSET
        else:
            creation_date = datetime.datetime.fromisoformat(_creation_date)

        _modified_date = d.pop("modifiedDate", UNSET)
        modified_date: datetime.datetime | Unset
        if isinstance(_modified_date, Unset):
            modified_date = UNSET
        else:
            modified_date = datetime.datetime.fromisoformat(_modified_date)

        unstructured_data_flr_browse_item_model = cls(
            name=name,
            type_=type_,
            size=size,
            item_state=item_state,
            versions_count=versions_count,
            location=location,
            creation_date=creation_date,
            modified_date=modified_date,
        )

        unstructured_data_flr_browse_item_model.additional_properties = d
        return unstructured_data_flr_browse_item_model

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
