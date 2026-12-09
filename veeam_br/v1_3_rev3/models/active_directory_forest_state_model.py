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
from ..models.e_active_directory_sla_mode import EActiveDirectorySlaMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_state_domain_model import (
        ActiveDirectoryForestStateDomainModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestStateModel")


@_attrs_define
class ActiveDirectoryForestStateModel:
    """State of an Active Directory forest, including the connection status, the last session and the SLA compliance status
    of the domains and domain controllers. To get the forest settings, such as credentials, SLA settings, backup jobs
    for unprotected domain controllers, schedule and domain controller mappings, run the [Get All Microsoft Active
    Directory Forests](Inventory-Browser#operation/GetActiveDirectoryForests) or [Get Microsoft Active Directory
    Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.

        Attributes:
            id (UUID): Forest ID assigned by Veeam Backup & Replication.
            root_domain_fqdn (str): Fully qualified DNS name of the forest root domain.
            root_domain_ad_id (UUID): Active Directory objectGUID of the forest root domain.
            credentials_id (UUID): ID of a standard credentials record used to connect to domain controllers of the Active
                Directory forest over LDAPS.
            sla_mode (EActiveDirectorySlaMode): SLA compliance mode of the Active Directory forest.

                | Enum Value | Description |
                |---|---|
                | Passive | Veeam Backup & Replication detects and reports unprotected domain controllers and does not change
                backup jobs. |
                | Active | Veeam Backup & Replication detects and reports unprotected domain controllers and adds them to the
                backup jobs that you select in `catchAllJobs.jobs`. |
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
                Directory forest. The property is `null` if the forest topology has never been rescanned.
            last_session_id (UUID | Unset): ID of the last session of the SLA Compliance job. The property is `null` if the
                job has no sessions yet.
            last_session_time (datetime.datetime | Unset): Date and time when the last session of the SLA Compliance job
                started. The property is `null` if the job has no sessions yet.
            last_connection_check_time (datetime.datetime | Unset): Date and time of the last attempt to connect to the
                Active Directory forest, whether the attempt succeeded or failed. The property is `null` if no rescan has run
                yet.
            domains (list[ActiveDirectoryForestStateDomainModel] | Unset): Array of root domains of the domain tree of the
                forest. Each domain contains its domain controllers, its SLA compliance status and its child domains in
                `childDomains`, so you can show the domain tree without getting each forest. Domains under another domain are
                listed in `childDomains` of that domain, not in this array.
            run_automatically (bool | Unset): If `true`, the forest is rescanned automatically on its configured schedule.
                If `false`, it is rescanned only on demand.
            next_rescan_time (datetime.datetime | Unset): Date and time of the next scheduled rescan of the Active Directory
                forest. The backup server calculates the value from the schedule of the forest. The property is `null` if
                `runAutomatically` is `false` or if the schedule has no next run.
    """

    id: UUID
    root_domain_fqdn: str
    root_domain_ad_id: UUID
    credentials_id: UUID
    sla_mode: EActiveDirectorySlaMode
    connection_status: EActiveDirectoryForestConnectionStatus
    description: str | Unset = UNSET
    last_rescan_time: datetime.datetime | Unset = UNSET
    last_session_id: UUID | Unset = UNSET
    last_session_time: datetime.datetime | Unset = UNSET
    last_connection_check_time: datetime.datetime | Unset = UNSET
    domains: list[ActiveDirectoryForestStateDomainModel] | Unset = UNSET
    run_automatically: bool | Unset = UNSET
    next_rescan_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        root_domain_fqdn = self.root_domain_fqdn

        root_domain_ad_id = str(self.root_domain_ad_id)

        credentials_id = str(self.credentials_id)

        sla_mode = self.sla_mode.value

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

        domains: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domains, Unset):
            domains = []
            for domains_item_data in self.domains:
                domains_item = domains_item_data.to_dict()
                domains.append(domains_item)

        run_automatically = self.run_automatically

        next_rescan_time: str | Unset = UNSET
        if not isinstance(self.next_rescan_time, Unset):
            next_rescan_time = self.next_rescan_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "rootDomainFqdn": root_domain_fqdn,
                "rootDomainAdId": root_domain_ad_id,
                "credentialsId": credentials_id,
                "slaMode": sla_mode,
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
        if domains is not UNSET:
            field_dict["domains"] = domains
        if run_automatically is not UNSET:
            field_dict["runAutomatically"] = run_automatically
        if next_rescan_time is not UNSET:
            field_dict["nextRescanTime"] = next_rescan_time

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_state_domain_model import (
            ActiveDirectoryForestStateDomainModel,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        root_domain_fqdn = d.pop("rootDomainFqdn")

        root_domain_ad_id = UUID(d.pop("rootDomainAdId"))

        credentials_id = UUID(d.pop("credentialsId"))

        sla_mode = EActiveDirectorySlaMode(d.pop("slaMode"))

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

        _domains = d.pop("domains", UNSET)
        domains: list[ActiveDirectoryForestStateDomainModel] | Unset = UNSET
        if _domains is not UNSET:
            domains = []
            for domains_item_data in _domains:
                domains_item = ActiveDirectoryForestStateDomainModel.from_dict(
                    domains_item_data
                )

                domains.append(domains_item)

        run_automatically = d.pop("runAutomatically", UNSET)

        _next_rescan_time = d.pop("nextRescanTime", UNSET)
        next_rescan_time: datetime.datetime | Unset
        if isinstance(_next_rescan_time, Unset):
            next_rescan_time = UNSET
        else:
            next_rescan_time = datetime.datetime.fromisoformat(_next_rescan_time)

        active_directory_forest_state_model = cls(
            id=id,
            root_domain_fqdn=root_domain_fqdn,
            root_domain_ad_id=root_domain_ad_id,
            credentials_id=credentials_id,
            sla_mode=sla_mode,
            connection_status=connection_status,
            description=description,
            last_rescan_time=last_rescan_time,
            last_session_id=last_session_id,
            last_session_time=last_session_time,
            last_connection_check_time=last_connection_check_time,
            domains=domains,
            run_automatically=run_automatically,
            next_rescan_time=next_rescan_time,
        )

        active_directory_forest_state_model.additional_properties = d
        return active_directory_forest_state_model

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
