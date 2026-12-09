from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureSubscriptionModel")


@_attrs_define
class AzureSubscriptionModel:
    """Microsoft Azure subscription.

    Attributes:
        id (UUID): ID of the Microsoft Azure subscription in the configuration database. To get the ID, run the [Get All
            Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        name (str | Unset): Name of the Microsoft Azure subscription.
        azure_subscription_id (str | Unset): Native Microsoft Azure subscription ID.
    """

    id: UUID
    name: str | Unset = UNSET
    azure_subscription_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        azure_subscription_id = self.azure_subscription_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if azure_subscription_id is not UNSET:
            field_dict["azureSubscriptionId"] = azure_subscription_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name", UNSET)

        azure_subscription_id = d.pop("azureSubscriptionId", UNSET)

        azure_subscription_model = cls(
            id=id,
            name=name,
            azure_subscription_id=azure_subscription_id,
        )

        azure_subscription_model.additional_properties = d
        return azure_subscription_model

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
