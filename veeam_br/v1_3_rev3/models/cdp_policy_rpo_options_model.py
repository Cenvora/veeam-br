from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_rpo_period_type import ECdpRpoPeriodType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_window_setting_model import BackupWindowSettingModel
    from ..models.cdp_policy_rpo_exceed_report_model import (
        CdpPolicyRpoExceedReportModel,
    )


T = TypeVar("T", bound="CdpPolicyRpoOptionsModel")


@_attrs_define
class CdpPolicyRpoOptionsModel:
    """Recovery point objective (RPO) options for the CDP policy.

    Attributes:
        period (int): Recovery point objective (RPO), that is, how often Veeam Backup & Replication creates short-term
            restore points. The time unit is defined in `kind`.
        kind (ECdpRpoPeriodType): Time unit of the RPO period and of the RPO reporting period.
        schedule (BackupWindowSettingModel): Time scheme that defines permitted days and hours for the job to start.
        hourly_offset (int | Unset): Start time within an hour, in minutes.
        warning_report (CdpPolicyRpoExceedReportModel | Unset): RPO reporting settings for the CDP policy. If new
            restore points are not transferred to the target within the specified period, the policy reports a warning or an
            error.
        failed_report (CdpPolicyRpoExceedReportModel | Unset): RPO reporting settings for the CDP policy. If new restore
            points are not transferred to the target within the specified period, the policy reports a warning or an error.
    """

    period: int
    kind: ECdpRpoPeriodType
    schedule: BackupWindowSettingModel
    hourly_offset: int | Unset = UNSET
    warning_report: CdpPolicyRpoExceedReportModel | Unset = UNSET
    failed_report: CdpPolicyRpoExceedReportModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        kind = self.kind.value

        schedule = self.schedule.to_dict()

        hourly_offset = self.hourly_offset

        warning_report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.warning_report, Unset):
            warning_report = self.warning_report.to_dict()

        failed_report: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failed_report, Unset):
            failed_report = self.failed_report.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period": period,
                "kind": kind,
                "schedule": schedule,
            }
        )
        if hourly_offset is not UNSET:
            field_dict["hourlyOffset"] = hourly_offset
        if warning_report is not UNSET:
            field_dict["warningReport"] = warning_report
        if failed_report is not UNSET:
            field_dict["failedReport"] = failed_report

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_window_setting_model import BackupWindowSettingModel
        from ..models.cdp_policy_rpo_exceed_report_model import (
            CdpPolicyRpoExceedReportModel,
        )

        d = dict(src_dict)
        period = d.pop("period")

        kind = ECdpRpoPeriodType(d.pop("kind"))

        schedule = BackupWindowSettingModel.from_dict(d.pop("schedule"))

        hourly_offset = d.pop("hourlyOffset", UNSET)

        _warning_report = d.pop("warningReport", UNSET)
        warning_report: CdpPolicyRpoExceedReportModel | Unset
        if isinstance(_warning_report, Unset):
            warning_report = UNSET
        else:
            warning_report = CdpPolicyRpoExceedReportModel.from_dict(_warning_report)

        _failed_report = d.pop("failedReport", UNSET)
        failed_report: CdpPolicyRpoExceedReportModel | Unset
        if isinstance(_failed_report, Unset):
            failed_report = UNSET
        else:
            failed_report = CdpPolicyRpoExceedReportModel.from_dict(_failed_report)

        cdp_policy_rpo_options_model = cls(
            period=period,
            kind=kind,
            schedule=schedule,
            hourly_offset=hourly_offset,
            warning_report=warning_report,
            failed_report=failed_report,
        )

        cdp_policy_rpo_options_model.additional_properties = d
        return cdp_policy_rpo_options_model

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
