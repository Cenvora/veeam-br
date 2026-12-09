from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_catch_all_jobs_spec import (
        ActiveDirectoryForestCatchAllJobsSpec,
    )
    from ..models.active_directory_forest_dc_mapping_spec import (
        ActiveDirectoryForestDcMappingSpec,
    )
    from ..models.active_directory_forest_schedule_spec import (
        ActiveDirectoryForestScheduleSpec,
    )
    from ..models.active_directory_forest_sla_monitoring_spec import (
        ActiveDirectoryForestSlaMonitoringSpec,
    )
    from ..models.active_directory_forest_sla_requirements_spec import (
        ActiveDirectoryForestSlaRequirementsSpec,
    )


T = TypeVar("T", bound="ActiveDirectoryForestSpec")


@_attrs_define
class ActiveDirectoryForestSpec:
    """Settings for an Active Directory forest. The [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) request does not connect to Active Directory, so specify
    `rootDomainFqdn` and `rootDomainAdId` returned by forest discovery.

        Attributes:
            root_domain_fqdn (str): Fully qualified domain name of the forest root domain, as returned by forest discovery.
                Veeam Backup & Replication uses the name to identify the forest and to connect to the forest during rescans.
            credentials_id (UUID): ID of the standard credentials record used to connect to domain controllers of the Active
                Directory forest over LDAPS during rescans. Veeam Backup & Replication does not use these credentials to install
                Veeam Agent. To specify credentials for Veeam Agent installation, use
                `catchAllJobs.agentDeployment.credentialsId`. To get the ID, run the [Get All
                Credentials](Credentials#operation/GetAllCreds) request.
            root_domain_ad_id (UUID): Active Directory objectGUID of the crossRef object of the forest root domain, as
                returned by forest discovery. The objectGUID identifies the forest. If a forest with this objectGUID is already
                added, the request fails.
            sla_monitoring (ActiveDirectoryForestSlaMonitoringSpec): SLA compliance settings of the Active Directory forest.
                To specify the SLA requirements, use the `slaRequirements` property.
            sla_requirements (ActiveDirectoryForestSlaRequirementsSpec): SLA requirements that backup jobs protecting domain
                controllers of the forest must meet.
            description (str | Unset): Description of the Active Directory forest.
            domain_controllers (list[ActiveDirectoryForestDcMappingSpec] | Unset): Array of domain controllers that you want
                to add with the forest, each with an optional machine mapping. Veeam Backup & Replication adds only the
                specified domain controllers, so specify every domain controller returned by forest discovery that you want to
                add. Domain controllers without `mapping` are added unmapped. The request does not discover or map domain
                controllers automatically.
            catch_all_jobs (ActiveDirectoryForestCatchAllJobsSpec | Unset): Backup jobs to which Veeam Backup & Replication
                can add unprotected domain controllers, and settings for automatic installation of Veeam Agent on unprotected
                domain controllers that are not mapped or are mapped to physical machines. Veeam Backup & Replication installs
                Veeam Agent only if `jobs` contains a job of the `Agent` platform.
            schedule (ActiveDirectoryForestScheduleSpec | Unset): Schedule settings for automatic rescans and SLA compliance
                checks of the Active Directory forest. Enable no more than one of the `daily`, `monthly`, `periodically` and
                `afterThisJob` options.
    """

    root_domain_fqdn: str
    credentials_id: UUID
    root_domain_ad_id: UUID
    sla_monitoring: ActiveDirectoryForestSlaMonitoringSpec
    sla_requirements: ActiveDirectoryForestSlaRequirementsSpec
    description: str | Unset = UNSET
    domain_controllers: list[ActiveDirectoryForestDcMappingSpec] | Unset = UNSET
    catch_all_jobs: ActiveDirectoryForestCatchAllJobsSpec | Unset = UNSET
    schedule: ActiveDirectoryForestScheduleSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        root_domain_fqdn = self.root_domain_fqdn

        credentials_id = str(self.credentials_id)

        root_domain_ad_id = str(self.root_domain_ad_id)

        sla_monitoring = self.sla_monitoring.to_dict()

        sla_requirements = self.sla_requirements.to_dict()

        description = self.description

        domain_controllers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domain_controllers, Unset):
            domain_controllers = []
            for domain_controllers_item_data in self.domain_controllers:
                domain_controllers_item = domain_controllers_item_data.to_dict()
                domain_controllers.append(domain_controllers_item)

        catch_all_jobs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.catch_all_jobs, Unset):
            catch_all_jobs = self.catch_all_jobs.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rootDomainFqdn": root_domain_fqdn,
                "credentialsId": credentials_id,
                "rootDomainAdId": root_domain_ad_id,
                "slaMonitoring": sla_monitoring,
                "slaRequirements": sla_requirements,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if domain_controllers is not UNSET:
            field_dict["domainControllers"] = domain_controllers
        if catch_all_jobs is not UNSET:
            field_dict["catchAllJobs"] = catch_all_jobs
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_catch_all_jobs_spec import (
            ActiveDirectoryForestCatchAllJobsSpec,
        )
        from ..models.active_directory_forest_dc_mapping_spec import (
            ActiveDirectoryForestDcMappingSpec,
        )
        from ..models.active_directory_forest_schedule_spec import (
            ActiveDirectoryForestScheduleSpec,
        )
        from ..models.active_directory_forest_sla_monitoring_spec import (
            ActiveDirectoryForestSlaMonitoringSpec,
        )
        from ..models.active_directory_forest_sla_requirements_spec import (
            ActiveDirectoryForestSlaRequirementsSpec,
        )

        d = dict(src_dict)
        root_domain_fqdn = d.pop("rootDomainFqdn")

        credentials_id = UUID(d.pop("credentialsId"))

        root_domain_ad_id = UUID(d.pop("rootDomainAdId"))

        sla_monitoring = ActiveDirectoryForestSlaMonitoringSpec.from_dict(
            d.pop("slaMonitoring")
        )

        sla_requirements = ActiveDirectoryForestSlaRequirementsSpec.from_dict(
            d.pop("slaRequirements")
        )

        description = d.pop("description", UNSET)

        _domain_controllers = d.pop("domainControllers", UNSET)
        domain_controllers: list[ActiveDirectoryForestDcMappingSpec] | Unset = UNSET
        if _domain_controllers is not UNSET:
            domain_controllers = []
            for domain_controllers_item_data in _domain_controllers:
                domain_controllers_item = ActiveDirectoryForestDcMappingSpec.from_dict(
                    domain_controllers_item_data
                )

                domain_controllers.append(domain_controllers_item)

        _catch_all_jobs = d.pop("catchAllJobs", UNSET)
        catch_all_jobs: ActiveDirectoryForestCatchAllJobsSpec | Unset
        if isinstance(_catch_all_jobs, Unset):
            catch_all_jobs = UNSET
        else:
            catch_all_jobs = ActiveDirectoryForestCatchAllJobsSpec.from_dict(
                _catch_all_jobs
            )

        _schedule = d.pop("schedule", UNSET)
        schedule: ActiveDirectoryForestScheduleSpec | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = ActiveDirectoryForestScheduleSpec.from_dict(_schedule)

        active_directory_forest_spec = cls(
            root_domain_fqdn=root_domain_fqdn,
            credentials_id=credentials_id,
            root_domain_ad_id=root_domain_ad_id,
            sla_monitoring=sla_monitoring,
            sla_requirements=sla_requirements,
            description=description,
            domain_controllers=domain_controllers,
            catch_all_jobs=catch_all_jobs,
            schedule=schedule,
        )

        active_directory_forest_spec.additional_properties = d
        return active_directory_forest_spec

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
