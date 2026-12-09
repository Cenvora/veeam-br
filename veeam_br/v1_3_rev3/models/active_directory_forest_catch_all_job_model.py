from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_dc_platform import EActiveDirectoryDcPlatform

T = TypeVar("T", bound="ActiveDirectoryForestCatchAllJobModel")


@_attrs_define
class ActiveDirectoryForestCatchAllJobModel:
    """Backup job to which Veeam Backup & Replication can add unprotected domain controllers. In the `Active` SLA
    compliance mode, Veeam Backup & Replication adds unprotected domain controllers of the job platform to the job. The
    model does not list the domain controllers that the job includes. The SLA Compliance job determines them.

        Attributes:
            job_id (UUID): ID of the backup job. To get the ID, run the [Get All Jobs](Jobs#operation/GetAllJobs) request.
            job_name (str): Name of the backup job. If the job no longer exists, the property contains an empty string.
            platform (EActiveDirectoryDcPlatform): Machine platform of a backup job to which Veeam Backup & Replication can
                add unprotected domain controllers. In the `Active` SLA compliance mode, Veeam Backup & Replication adds an
                unprotected domain controller only to a job whose `platform` matches the way the domain controller is backed up.

                | Enum Value | Description |
                |---|---|
                | VSphere | VMware vSphere VM. |
                | HyperV | Microsoft Hyper-V VM. |
                | Agent | Physical machine protected by Veeam Agent. |
    """

    job_id: UUID
    job_name: str
    platform: EActiveDirectoryDcPlatform
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        job_name = self.job_name

        platform = self.platform.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "jobName": job_name,
                "platform": platform,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        job_id = UUID(d.pop("jobId"))

        job_name = d.pop("jobName")

        platform = EActiveDirectoryDcPlatform(d.pop("platform"))

        active_directory_forest_catch_all_job_model = cls(
            job_id=job_id,
            job_name=job_name,
            platform=platform,
        )

        active_directory_forest_catch_all_job_model.additional_properties = d
        return active_directory_forest_catch_all_job_model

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
