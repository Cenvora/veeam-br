from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_retention_period_type import ECdpRetentionPeriodType

T = TypeVar("T", bound="CdpPolicyShortTermRetentionModel")


@_attrs_define
class CdpPolicyShortTermRetentionModel:
    """Short-term retention options for the CDP policy.

    Attributes:
        period (int): Period for which Veeam Backup & Replication keeps short-term restore points. The time unit is
            defined in `kind`.
        kind (ECdpRetentionPeriodType): Time unit of the CDP retention period.
    """

    period: int
    kind: ECdpRetentionPeriodType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        kind = self.kind.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        period = d.pop("period")

        kind = ECdpRetentionPeriodType(d.pop("kind"))

        cdp_policy_short_term_retention_model = cls(
            period=period,
            kind=kind,
        )

        cdp_policy_short_term_retention_model.additional_properties = d
        return cdp_policy_short_term_retention_model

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
