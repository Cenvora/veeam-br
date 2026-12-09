from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_forest_connection_status import (
    EActiveDirectoryForestConnectionStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_catch_all_jobs_model import (
        ActiveDirectoryForestCatchAllJobsModel,
    )
    from ..models.active_directory_forest_domain_model import (
        ActiveDirectoryForestDomainModel,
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


T = TypeVar("T", bound="ActiveDirectoryForestModel")


@_attrs_define
class ActiveDirectoryForestModel:
    """Active Directory forest settings.<p>The `rootDomainFqdn`, `rootDomainAdId`, `credentialsId`, `slaMonitoring`,
    `slaRequirements` and `schedule` properties have the same format as in the [Add Microsoft Active Directory
    Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request. The model is also the request body of the
    [Edit Microsoft Active Directory Forest](Inventory-Browser#operation/EditActiveDirectoryForest) request, so you can
    change the forest returned by the [Get Microsoft Active Directory Forest](Inventory-
    Browser#operation/GetActiveDirectoryForest) request and send it back.</p><p>When you edit the forest, consider the
    following&#58;<ul> <li>`id` must match the forest ID in the path, and `rootDomainFqdn` and `rootDomainAdId` must
    match the forest. You cannot change the forest identity.</li> <li>Veeam Backup & Replication ignores the read-only
    properties `lastRescanTime`, `lastSessionId`, `lastSessionTime`, `connectionStatus`, `lastConnectionCheckTime`,
    `nextRescanTime`, `catchAllJobs.jobs[].jobName` and all properties under `domains`, except `dcObjectGuid`, `mapping`
    and `machine` of each domain controller.</li> <li>`catchAllJobs`, `slaMonitoring`, `slaRequirements` and `schedule`
    are optional. If you omit one of these properties, the forest keeps its current settings.</li></ul></p>

        Attributes:
            id (UUID): Forest ID assigned by Veeam Backup & Replication.
            root_domain_fqdn (str): Fully qualified DNS name of the forest root domain. You cannot change the value when you
                edit the forest.
            root_domain_ad_id (UUID): Active Directory objectGUID of the forest root domain. You cannot change the value
                when you edit the forest.
            credentials_id (UUID): ID of the standard credentials record used to connect to domain controllers of the Active
                Directory forest over LDAPS. Veeam Backup & Replication does not use these credentials to install Veeam Agent.
                To specify credentials for Veeam Agent installation, use `catchAllJobs.agentDeployment.credentialsId`. To get
                the ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            connection_status (EActiveDirectoryForestConnectionStatus): Result of the connection to the Active Directory
                forest during the last session of the SLA Compliance job.

                | Enum Value | Description |
                |---|---|
                | Disconnected | The SLA Compliance job could not connect to the forest, the server that responded belongs to
                another forest, the automatic rescan schedule of the forest is disabled, or the forest has never been rescanned.
                |
                | Connected | The SLA Compliance job connected to the forest, and the server that responded belongs to this
                forest. |

                The connection status does not include SLA compliance. Veeam Backup & Replication reports the SLA compliance
                status for each domain in `domains[].status`.
            description (str | Unset): Description of the Active Directory forest.
            last_rescan_time (datetime.datetime | Unset): Date and time of the last successful topology rescan of the Active
                Directory forest. The property is `null` if the forest topology has never been rescanned. Veeam Backup &
                Replication ignores this value in the [Edit Microsoft Active Directory Forest](Inventory-
                Browser#operation/EditActiveDirectoryForest) request.
            last_session_id (UUID | Unset): ID of the last session of the SLA Compliance job. The property is `null` if the
                job has no sessions yet. Veeam Backup & Replication ignores this value in the [Edit Microsoft Active Directory
                Forest](Inventory-Browser#operation/EditActiveDirectoryForest) request.
            last_session_time (datetime.datetime | Unset): Date and time when the last session of the SLA Compliance job
                started. The property is `null` if the job has no sessions yet. Veeam Backup & Replication ignores this value in
                the [Edit Microsoft Active Directory Forest](Inventory-Browser#operation/EditActiveDirectoryForest) request.
            last_connection_check_time (datetime.datetime | Unset): Date and time of the last attempt to connect to the
                Active Directory forest, whether the attempt succeeded or failed. The property is `null` if no rescan has run
                yet. Veeam Backup & Replication updates this value on every rescan attempt and updates `lastRescanTime` only if
                the rescan succeeds. If `lastConnectionCheckTime` is later than `lastRescanTime` and `connectionStatus` is
                `Disconnected`, the last rescan failed, and the topology in the response is outdated. Veeam Backup & Replication
                ignores this value in the [Edit Microsoft Active Directory Forest](Inventory-
                Browser#operation/EditActiveDirectoryForest) request.
            next_rescan_time (datetime.datetime | Unset): Date and time of the next scheduled rescan of the Active Directory
                forest. The backup server calculates the value from the `schedule` settings. The property is `null` if the
                forest is not rescanned automatically (`schedule.runAutomatically` is `false`) or if the schedule has no next
                run. Veeam Backup & Replication ignores this value in the [Edit Microsoft Active Directory Forest](Inventory-
                Browser#operation/EditActiveDirectoryForest) request.
            catch_all_jobs (ActiveDirectoryForestCatchAllJobsModel | Unset): Backup jobs to which Veeam Backup & Replication
                can add unprotected domain controllers, and settings for automatic installation of Veeam Agent on unprotected
                domain controllers that are not mapped or are mapped to physical machines.
            sla_monitoring (ActiveDirectoryForestSlaMonitoringSpec | Unset): SLA compliance settings of the Active Directory
                forest. To specify the SLA requirements, use the `slaRequirements` property.
            sla_requirements (ActiveDirectoryForestSlaRequirementsSpec | Unset): SLA requirements that backup jobs
                protecting domain controllers of the forest must meet.
            schedule (ActiveDirectoryForestScheduleSpec | Unset): Schedule settings for automatic rescans and SLA compliance
                checks of the Active Directory forest. Enable no more than one of the `daily`, `monthly`, `periodically` and
                `afterThisJob` options.
            domains (list[ActiveDirectoryForestDomainModel] | Unset): Array of root domains of the domain tree of the
                forest. Each domain contains its domain controllers, its SLA compliance status and its child domains in
                `childDomains`. Domains under another domain are listed in `childDomains` of that domain, not in this array. The
                `status` property of each domain contains the status that the last session of the SLA Compliance job set.<p>To
                change domain controller mappings when you edit the forest, specify the domain controllers in this array. Veeam
                Backup & Replication identifies each domain controller by `dcObjectGuid` and applies its `mapping` and
                `machine`. The domain controller must already be added to the forest. For details, see the description of
                `ActiveDirectoryForestDomainControllerModel`. Domain controllers that you do not specify keep their current
                mappings. You cannot add or remove domain controllers. Veeam Backup & Replication ignores the domain under which
                you list a domain controller.</p>
    """

    id: UUID
    root_domain_fqdn: str
    root_domain_ad_id: UUID
    credentials_id: UUID
    connection_status: EActiveDirectoryForestConnectionStatus
    description: str | Unset = UNSET
    last_rescan_time: datetime.datetime | Unset = UNSET
    last_session_id: UUID | Unset = UNSET
    last_session_time: datetime.datetime | Unset = UNSET
    last_connection_check_time: datetime.datetime | Unset = UNSET
    next_rescan_time: datetime.datetime | Unset = UNSET
    catch_all_jobs: ActiveDirectoryForestCatchAllJobsModel | Unset = UNSET
    sla_monitoring: ActiveDirectoryForestSlaMonitoringSpec | Unset = UNSET
    sla_requirements: ActiveDirectoryForestSlaRequirementsSpec | Unset = UNSET
    schedule: ActiveDirectoryForestScheduleSpec | Unset = UNSET
    domains: list[ActiveDirectoryForestDomainModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        root_domain_fqdn = self.root_domain_fqdn

        root_domain_ad_id = str(self.root_domain_ad_id)

        credentials_id = str(self.credentials_id)

        connection_status = self.connection_status.value

        description = self.description

        last_rescan_time: str | Unset = UNSET
        if not isinstance(self.last_rescan_time, Unset):
            last_rescan_time = self.last_rescan_time.isoformat()

        last_session_id: str | Unset = UNSET
        if not isinstance(self.last_session_id, Unset):
            last_session_id = str(self.last_session_id)

        last_session_time: str | Unset = UNSET
        if not isinstance(self.last_session_time, Unset):
            last_session_time = self.last_session_time.isoformat()

        last_connection_check_time: str | Unset = UNSET
        if not isinstance(self.last_connection_check_time, Unset):
            last_connection_check_time = self.last_connection_check_time.isoformat()

        next_rescan_time: str | Unset = UNSET
        if not isinstance(self.next_rescan_time, Unset):
            next_rescan_time = self.next_rescan_time.isoformat()

        catch_all_jobs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.catch_all_jobs, Unset):
            catch_all_jobs = self.catch_all_jobs.to_dict()

        sla_monitoring: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sla_monitoring, Unset):
            sla_monitoring = self.sla_monitoring.to_dict()

        sla_requirements: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sla_requirements, Unset):
            sla_requirements = self.sla_requirements.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domains, Unset):
            domains = []
            for domains_item_data in self.domains:
                domains_item = domains_item_data.to_dict()
                domains.append(domains_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "rootDomainFqdn": root_domain_fqdn,
                "rootDomainAdId": root_domain_ad_id,
                "credentialsId": credentials_id,
                "connectionStatus": connection_status,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if last_rescan_time is not UNSET:
            field_dict["lastRescanTime"] = last_rescan_time
        if last_session_id is not UNSET:
            field_dict["lastSessionId"] = last_session_id
        if last_session_time is not UNSET:
            field_dict["lastSessionTime"] = last_session_time
        if last_connection_check_time is not UNSET:
            field_dict["lastConnectionCheckTime"] = last_connection_check_time
        if next_rescan_time is not UNSET:
            field_dict["nextRescanTime"] = next_rescan_time
        if catch_all_jobs is not UNSET:
            field_dict["catchAllJobs"] = catch_all_jobs
        if sla_monitoring is not UNSET:
            field_dict["slaMonitoring"] = sla_monitoring
        if sla_requirements is not UNSET:
            field_dict["slaRequirements"] = sla_requirements
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if domains is not UNSET:
            field_dict["domains"] = domains

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_catch_all_jobs_model import (
            ActiveDirectoryForestCatchAllJobsModel,
        )
        from ..models.active_directory_forest_domain_model import (
            ActiveDirectoryForestDomainModel,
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
        id = UUID(d.pop("id"))

        root_domain_fqdn = d.pop("rootDomainFqdn")

        root_domain_ad_id = UUID(d.pop("rootDomainAdId"))

        credentials_id = UUID(d.pop("credentialsId"))

        connection_status = EActiveDirectoryForestConnectionStatus(
            d.pop("connectionStatus")
        )

        description = d.pop("description", UNSET)

        _last_rescan_time = d.pop("lastRescanTime", UNSET)
        last_rescan_time: datetime.datetime | Unset
        if isinstance(_last_rescan_time, Unset):
            last_rescan_time = UNSET
        else:
            last_rescan_time = datetime.datetime.fromisoformat(_last_rescan_time)

        _last_session_id = d.pop("lastSessionId", UNSET)
        last_session_id: UUID | Unset
        if isinstance(_last_session_id, Unset):
            last_session_id = UNSET
        else:
            last_session_id = UUID(_last_session_id)

        _last_session_time = d.pop("lastSessionTime", UNSET)
        last_session_time: datetime.datetime | Unset
        if isinstance(_last_session_time, Unset):
            last_session_time = UNSET
        else:
            last_session_time = datetime.datetime.fromisoformat(_last_session_time)

        _last_connection_check_time = d.pop("lastConnectionCheckTime", UNSET)
        last_connection_check_time: datetime.datetime | Unset
        if isinstance(_last_connection_check_time, Unset):
            last_connection_check_time = UNSET
        else:
            last_connection_check_time = datetime.datetime.fromisoformat(
                _last_connection_check_time
            )

        _next_rescan_time = d.pop("nextRescanTime", UNSET)
        next_rescan_time: datetime.datetime | Unset
        if isinstance(_next_rescan_time, Unset):
            next_rescan_time = UNSET
        else:
            next_rescan_time = datetime.datetime.fromisoformat(_next_rescan_time)

        _catch_all_jobs = d.pop("catchAllJobs", UNSET)
        catch_all_jobs: ActiveDirectoryForestCatchAllJobsModel | Unset
        if isinstance(_catch_all_jobs, Unset):
            catch_all_jobs = UNSET
        else:
            catch_all_jobs = ActiveDirectoryForestCatchAllJobsModel.from_dict(
                _catch_all_jobs
            )

        _sla_monitoring = d.pop("slaMonitoring", UNSET)
        sla_monitoring: ActiveDirectoryForestSlaMonitoringSpec | Unset
        if isinstance(_sla_monitoring, Unset):
            sla_monitoring = UNSET
        else:
            sla_monitoring = ActiveDirectoryForestSlaMonitoringSpec.from_dict(
                _sla_monitoring
            )

        _sla_requirements = d.pop("slaRequirements", UNSET)
        sla_requirements: ActiveDirectoryForestSlaRequirementsSpec | Unset
        if isinstance(_sla_requirements, Unset):
            sla_requirements = UNSET
        else:
            sla_requirements = ActiveDirectoryForestSlaRequirementsSpec.from_dict(
                _sla_requirements
            )

        _schedule = d.pop("schedule", UNSET)
        schedule: ActiveDirectoryForestScheduleSpec | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = ActiveDirectoryForestScheduleSpec.from_dict(_schedule)

        _domains = d.pop("domains", UNSET)
        domains: list[ActiveDirectoryForestDomainModel] | Unset = UNSET
        if _domains is not UNSET:
            domains = []
            for domains_item_data in _domains:
                domains_item = ActiveDirectoryForestDomainModel.from_dict(
                    domains_item_data
                )

                domains.append(domains_item)

        active_directory_forest_model = cls(
            id=id,
            root_domain_fqdn=root_domain_fqdn,
            root_domain_ad_id=root_domain_ad_id,
            credentials_id=credentials_id,
            connection_status=connection_status,
            description=description,
            last_rescan_time=last_rescan_time,
            last_session_id=last_session_id,
            last_session_time=last_session_time,
            last_connection_check_time=last_connection_check_time,
            next_rescan_time=next_rescan_time,
            catch_all_jobs=catch_all_jobs,
            sla_monitoring=sla_monitoring,
            sla_requirements=sla_requirements,
            schedule=schedule,
            domains=domains,
        )

        active_directory_forest_model.additional_properties = d
        return active_directory_forest_model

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
