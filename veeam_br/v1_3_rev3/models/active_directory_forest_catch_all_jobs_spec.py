from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_forest_agent_deployment_spec import (
        ActiveDirectoryForestAgentDeploymentSpec,
    )
    from ..models.active_directory_forest_catch_all_job_spec import (
        ActiveDirectoryForestCatchAllJobSpec,
    )


T = TypeVar("T", bound="ActiveDirectoryForestCatchAllJobsSpec")


@_attrs_define
class ActiveDirectoryForestCatchAllJobsSpec:
    """Backup jobs to which Veeam Backup & Replication can add unprotected domain controllers, and settings for automatic
    installation of Veeam Agent on unprotected domain controllers that are not mapped or are mapped to physical
    machines. Veeam Backup & Replication installs Veeam Agent only if `jobs` contains a job of the `Agent` platform.

        Attributes:
            jobs (list[ActiveDirectoryForestCatchAllJobSpec]): Array of backup jobs to which Veeam Backup & Replication can
                add unprotected domain controllers. Each item specifies a backup job and the machine platform of the job. Veeam
                Backup & Replication adds each domain controller only to a job of the same platform that meets the SLA
                requirements.
            agent_deployment (ActiveDirectoryForestAgentDeploymentSpec): Settings for automatic installation of Veeam Agent
                on unprotected domain controllers that are not mapped or are mapped to physical machines. Veeam Backup &
                Replication installs Veeam Agent only if `catchAllJobs.jobs` contains a job of the `Agent` platform. After Veeam
                Agent is installed, the domain controller is mapped as a physical machine and added to the Veeam Agent backup
                job.
    """

    jobs: list[ActiveDirectoryForestCatchAllJobSpec]
    agent_deployment: ActiveDirectoryForestAgentDeploymentSpec
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        jobs = []
        for jobs_item_data in self.jobs:
            jobs_item = jobs_item_data.to_dict()
            jobs.append(jobs_item)

        agent_deployment = self.agent_deployment.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobs": jobs,
                "agentDeployment": agent_deployment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_agent_deployment_spec import (
            ActiveDirectoryForestAgentDeploymentSpec,
        )
        from ..models.active_directory_forest_catch_all_job_spec import (
            ActiveDirectoryForestCatchAllJobSpec,
        )

        d = dict(src_dict)
        jobs = []
        _jobs = d.pop("jobs")
        for jobs_item_data in _jobs:
            jobs_item = ActiveDirectoryForestCatchAllJobSpec.from_dict(jobs_item_data)

            jobs.append(jobs_item)

        agent_deployment = ActiveDirectoryForestAgentDeploymentSpec.from_dict(
            d.pop("agentDeployment")
        )

        active_directory_forest_catch_all_jobs_spec = cls(
            jobs=jobs,
            agent_deployment=agent_deployment,
        )

        active_directory_forest_catch_all_jobs_spec.additional_properties = d
        return active_directory_forest_catch_all_jobs_spec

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
