from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_dc_platform import EActiveDirectoryDcPlatform
from ..models.e_active_directory_protecting_job_status import (
    EActiveDirectoryProtectingJobStatus,
)

T = TypeVar("T", bound="ActiveDirectoryProtectingJobSuggestion")


@_attrs_define
class ActiveDirectoryProtectingJobSuggestion:
    """Backup job that already includes one or more of the checked domain controllers. The `domainControllers` property
    lists the checked domain controllers that the job includes. To select the job as a job to which Veeam Backup &
    Replication can add unprotected domain controllers, specify `jobId` and `platform` in `catchAllJobs.jobs` of the
    [Add Microsoft Active Directory Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) or [Edit Microsoft
    Active Directory Forest](Inventory-Browser#operation/EditActiveDirectoryForest) request.

        Attributes:
            job_id (UUID): ID of the backup job.
            job_name (str): Name of the backup job at the time of discovery.
            platform (EActiveDirectoryDcPlatform): Machine platform of a backup job to which Veeam Backup & Replication can
                add unprotected domain controllers. In the `Active` SLA compliance mode, Veeam Backup & Replication adds an
                unprotected domain controller only to a job whose `platform` matches the way the domain controller is backed up.

                | Enum Value | Description |
                |---|---|
                | VSphere | VMware vSphere VM. |
                | HyperV | Microsoft Hyper-V VM. |
                | Agent | Physical machine protected by Veeam Agent. |
            status (EActiveDirectoryProtectingJobStatus): Way in which the backup job backs up the domain controllers. With
                both values, the job includes the domain controllers. The values differ only in the consistency of the Active
                Directory database.

                | Enum Value | Description |
                |---|---|
                | Included | The job processes the domain controllers with application-aware processing. |
                | IncludedWithoutApplicationAwareProcessing | Application-aware processing is disabled for at least one domain
                controller. The Active Directory database in the backup is crash-consistent, and you cannot use it for Active
                Directory recovery. |

                The value corresponds to `isApplicationAwareProcessingEnabled`.
            is_application_aware_processing_enabled (bool): If `true`, application-aware processing is enabled for all
                domain controllers in `domainControllers`. If `false`, the Active Directory database in the backups of the job
                is crash-consistent, and you cannot use it for Active Directory recovery. Veeam Backup & Replication still
                suggests the job but lists jobs with the `true` value first.
            domain_controllers (list[UUID]): Array of Active Directory objectGUIDs of the checked domain controllers that
                the job includes.
    """

    job_id: UUID
    job_name: str
    platform: EActiveDirectoryDcPlatform
    status: EActiveDirectoryProtectingJobStatus
    is_application_aware_processing_enabled: bool
    domain_controllers: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        job_name = self.job_name

        platform = self.platform.value

        status = self.status.value

        is_application_aware_processing_enabled = (
            self.is_application_aware_processing_enabled
        )

        domain_controllers = []
        for domain_controllers_item_data in self.domain_controllers:
            domain_controllers_item = str(domain_controllers_item_data)
            domain_controllers.append(domain_controllers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "jobName": job_name,
                "platform": platform,
                "status": status,
                "isApplicationAwareProcessingEnabled": is_application_aware_processing_enabled,
                "domainControllers": domain_controllers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        job_id = UUID(d.pop("jobId"))

        job_name = d.pop("jobName")

        platform = EActiveDirectoryDcPlatform(d.pop("platform"))

        status = EActiveDirectoryProtectingJobStatus(d.pop("status"))

        is_application_aware_processing_enabled = d.pop(
            "isApplicationAwareProcessingEnabled"
        )

        domain_controllers = []
        _domain_controllers = d.pop("domainControllers")
        for domain_controllers_item_data in _domain_controllers:
            domain_controllers_item = UUID(domain_controllers_item_data)

            domain_controllers.append(domain_controllers_item)

        active_directory_protecting_job_suggestion = cls(
            job_id=job_id,
            job_name=job_name,
            platform=platform,
            status=status,
            is_application_aware_processing_enabled=is_application_aware_processing_enabled,
            domain_controllers=domain_controllers,
        )

        active_directory_protecting_job_suggestion.additional_properties = d
        return active_directory_protecting_job_suggestion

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
