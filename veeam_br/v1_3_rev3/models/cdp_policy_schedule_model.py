from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cdp_policy_long_term_retention_model import (
        CdpPolicyLongTermRetentionModel,
    )
    from ..models.cdp_policy_rpo_options_model import CdpPolicyRpoOptionsModel
    from ..models.cdp_policy_short_term_retention_model import (
        CdpPolicyShortTermRetentionModel,
    )


T = TypeVar("T", bound="CdpPolicyScheduleModel")


@_attrs_define
class CdpPolicyScheduleModel:
    """CDP policy schedule options.

    Attributes:
        rpo_options (CdpPolicyRpoOptionsModel): Recovery point objective (RPO) options for the CDP policy.
        short_term_retention (CdpPolicyShortTermRetentionModel): Short-term retention options for the CDP policy.
        long_term_retention (CdpPolicyLongTermRetentionModel): Long-term retention options for the CDP policy.
    """

    rpo_options: CdpPolicyRpoOptionsModel
    short_term_retention: CdpPolicyShortTermRetentionModel
    long_term_retention: CdpPolicyLongTermRetentionModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rpo_options = self.rpo_options.to_dict()

        short_term_retention = self.short_term_retention.to_dict()

        long_term_retention = self.long_term_retention.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rpoOptions": rpo_options,
                "shortTermRetention": short_term_retention,
                "longTermRetention": long_term_retention,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_policy_long_term_retention_model import (
            CdpPolicyLongTermRetentionModel,
        )
        from ..models.cdp_policy_rpo_options_model import CdpPolicyRpoOptionsModel
        from ..models.cdp_policy_short_term_retention_model import (
            CdpPolicyShortTermRetentionModel,
        )

        d = dict(src_dict)
        rpo_options = CdpPolicyRpoOptionsModel.from_dict(d.pop("rpoOptions"))

        short_term_retention = CdpPolicyShortTermRetentionModel.from_dict(
            d.pop("shortTermRetention")
        )

        long_term_retention = CdpPolicyLongTermRetentionModel.from_dict(
            d.pop("longTermRetention")
        )

        cdp_policy_schedule_model = cls(
            rpo_options=rpo_options,
            short_term_retention=short_term_retention,
            long_term_retention=long_term_retention,
        )

        cdp_policy_schedule_model.additional_properties = d
        return cdp_policy_schedule_model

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
