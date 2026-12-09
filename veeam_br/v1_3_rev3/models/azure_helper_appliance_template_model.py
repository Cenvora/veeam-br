from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_helper_appliance_template_spec import (
        AzureHelperApplianceTemplateSpec,
    )


T = TypeVar("T", bound="AzureHelperApplianceTemplateModel")


@_attrs_define
class AzureHelperApplianceTemplateModel:
    """Azure helper appliance template.

    Attributes:
        id (UUID): Azure helper appliance template ID.
        spec (AzureHelperApplianceTemplateSpec): Azure helper appliance template.
        subscription_name (str | Unset): Name of the Microsoft Azure subscription specified in the template, in the
            `{subscription name} ({account name})` format, where the account name is the name of the owning Microsoft Azure
            Compute account. The property is omitted if the subscription is no longer registered on the backup server.
    """

    id: UUID
    spec: AzureHelperApplianceTemplateSpec
    subscription_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        spec = self.spec.to_dict()

        subscription_name = self.subscription_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "spec": spec,
            }
        )
        if subscription_name is not UNSET:
            field_dict["subscriptionName"] = subscription_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.azure_helper_appliance_template_spec import (
            AzureHelperApplianceTemplateSpec,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        spec = AzureHelperApplianceTemplateSpec.from_dict(d.pop("spec"))

        subscription_name = d.pop("subscriptionName", UNSET)

        azure_helper_appliance_template_model = cls(
            id=id,
            spec=spec,
            subscription_name=subscription_name,
        )

        azure_helper_appliance_template_model.additional_properties = d
        return azure_helper_appliance_template_model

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
