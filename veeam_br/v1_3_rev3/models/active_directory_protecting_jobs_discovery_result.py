from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_protecting_job_suggestion import (
        ActiveDirectoryProtectingJobSuggestion,
    )


T = TypeVar("T", bound="ActiveDirectoryProtectingJobsDiscoveryResult")


@_attrs_define
class ActiveDirectoryProtectingJobsDiscoveryResult:
    """Details on backup jobs that already include the checked domain controllers. Each item contains `jobId` and
    `platform` of the job. To select a job to which Veeam Backup & Replication can add unprotected domain controllers,
    specify these values in `catchAllJobs.jobs` of the [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) or [Edit Microsoft Active Directory Forest](Inventory-
    Browser#operation/EditActiveDirectoryForest) request.

        Attributes:
            jobs (list[ActiveDirectoryProtectingJobSuggestion]): Array of backup jobs that already include the checked
                domain controllers, one item for each job.
    """

    jobs: list[ActiveDirectoryProtectingJobSuggestion]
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
        from ..models.active_directory_protecting_job_suggestion import (
            ActiveDirectoryProtectingJobSuggestion,
        )

        d = dict(src_dict)
        jobs = []
        _jobs = d.pop("jobs")
        for jobs_item_data in _jobs:
            jobs_item = ActiveDirectoryProtectingJobSuggestion.from_dict(jobs_item_data)

            jobs.append(jobs_item)

        active_directory_protecting_jobs_discovery_result = cls(
            jobs=jobs,
        )

        active_directory_protecting_jobs_discovery_result.additional_properties = d
        return active_directory_protecting_jobs_discovery_result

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
