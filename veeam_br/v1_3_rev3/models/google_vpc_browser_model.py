from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.google_vpc_subnet_model import GoogleVPCSubnetModel


T = TypeVar("T", bound="GoogleVPCBrowserModel")


@_attrs_define
class GoogleVPCBrowserModel:
    """Google Compute Engine VPC network.

    Attributes:
        vpc_name (str | Unset): VPC network name.
        vpc_id (str | Unset): VPC network ID. The ID identifies the VPC network if network names are not unique within
            the project.
        subnets (list[GoogleVPCSubnetModel] | Unset): Array of VPC subnets available in the region.
    """

    vpc_name: str | Unset = UNSET
    vpc_id: str | Unset = UNSET
    subnets: list[GoogleVPCSubnetModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vpc_name = self.vpc_name

        vpc_id = self.vpc_id

        subnets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.subnets, Unset):
            subnets = []
            for subnets_item_data in self.subnets:
                subnets_item = subnets_item_data.to_dict()
                subnets.append(subnets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vpc_name is not UNSET:
            field_dict["vpcName"] = vpc_name
        if vpc_id is not UNSET:
            field_dict["vpcId"] = vpc_id
        if subnets is not UNSET:
            field_dict["subnets"] = subnets

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.google_vpc_subnet_model import GoogleVPCSubnetModel

        d = dict(src_dict)
        vpc_name = d.pop("vpcName", UNSET)

        vpc_id = d.pop("vpcId", UNSET)

        _subnets = d.pop("subnets", UNSET)
        subnets: list[GoogleVPCSubnetModel] | Unset = UNSET
        if _subnets is not UNSET:
            subnets = []
            for subnets_item_data in _subnets:
                subnets_item = GoogleVPCSubnetModel.from_dict(subnets_item_data)

                subnets.append(subnets_item)

        google_vpc_browser_model = cls(
            vpc_name=vpc_name,
            vpc_id=vpc_id,
            subnets=subnets,
        )

        google_vpc_browser_model.additional_properties = d
        return google_vpc_browser_model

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
