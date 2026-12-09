from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_rpo_period_type import ECdpRpoPeriodType

T = TypeVar("T", bound="CdpPolicyRpoExceedReportModel")


@_attrs_define
class CdpPolicyRpoExceedReportModel:
    """RPO reporting settings for the CDP policy. If new restore points are not transferred to the target within the
    specified period, the policy reports a warning or an error.

        Attributes:
            is_enabled (bool): If `true`, RPO reporting is enabled.
            period (int): Period after which the policy reports a warning or an error if new restore points are not
                transferred to the target. The time unit is defined in `kind`.
            kind (ECdpRpoPeriodType): Time unit of the RPO period and of the RPO reporting period.
    """

    is_enabled: bool
    period: int
    kind: ECdpRpoPeriodType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        period = self.period

        kind = self.kind.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
                "period": period,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        period = d.pop("period")

        kind = ECdpRpoPeriodType(d.pop("kind"))

        cdp_policy_rpo_exceed_report_model = cls(
            is_enabled=is_enabled,
            period=period,
            kind=kind,
        )

        cdp_policy_rpo_exceed_report_model.additional_properties = d
        return cdp_policy_rpo_exceed_report_model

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
