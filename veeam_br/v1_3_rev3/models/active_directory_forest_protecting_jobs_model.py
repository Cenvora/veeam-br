from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_forest_protecting_job_model import (
        ActiveDirectoryForestProtectingJobModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestProtectingJobsModel")


@_attrs_define
class ActiveDirectoryForestProtectingJobsModel:
    """Protecting jobs of the Active Directory forest. A protecting job is a backup job that backs up domain controllers of
    the forest in a way that meets the SLA requirements of the forest. The model groups domain controllers by job. Jobs
    that include a domain controller but do not meet the requirements are not listed. If you delete a backup job, Veeam
    Backup & Replication removes the job from the protecting jobs immediately. The array of jobs can be empty.

        Attributes:
            jobs (list[ActiveDirectoryForestProtectingJobModel]): Array of backup jobs that protect domain controllers of
                the forest, one item for each job.
    """

    jobs: list[ActiveDirectoryForestProtectingJobModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        jobs = []
        for jobs_item_data in self.jobs:
            jobs_item = jobs_item_data.to_dict()
            jobs.append(jobs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobs": jobs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_protecting_job_model import (
            ActiveDirectoryForestProtectingJobModel,
        )

        d = dict(src_dict)
        jobs = []
        _jobs = d.pop("jobs")
        for jobs_item_data in _jobs:
            jobs_item = ActiveDirectoryForestProtectingJobModel.from_dict(
                jobs_item_data
            )

            jobs.append(jobs_item)

        active_directory_forest_protecting_jobs_model = cls(
            jobs=jobs,
        )

        active_directory_forest_protecting_jobs_model.additional_properties = d
        return active_directory_forest_protecting_jobs_model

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
