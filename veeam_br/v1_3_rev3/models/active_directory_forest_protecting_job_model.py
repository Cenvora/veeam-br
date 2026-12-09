from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_forest_protecting_job_dc_model import (
        ActiveDirectoryForestProtectingJobDcModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestProtectingJobModel")


@_attrs_define
class ActiveDirectoryForestProtectingJobModel:
    """Backup job that protects one or more domain controllers of the Active Directory forest, and the domain controllers
    that the job protects.

        Attributes:
            job_id (UUID): ID of the backup job that covers the listed domain controllers.
            job_name (str): Name of the backup job. If Veeam Backup & Replication cannot get the job name, the property
                contains an empty string. The response does not contain deleted jobs.
            domain_controllers (list[ActiveDirectoryForestProtectingJobDcModel]): Array of domain controllers of the forest
                that the job protects.
    """

    job_id: UUID
    job_name: str
    domain_controllers: list[ActiveDirectoryForestProtectingJobDcModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        job_name = self.job_name

        domain_controllers = []
        for domain_controllers_item_data in self.domain_controllers:
            domain_controllers_item = domain_controllers_item_data.to_dict()
            domain_controllers.append(domain_controllers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "jobName": job_name,
                "domainControllers": domain_controllers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_protecting_job_dc_model import (
            ActiveDirectoryForestProtectingJobDcModel,
        )

        d = dict(src_dict)
        job_id = UUID(d.pop("jobId"))

        job_name = d.pop("jobName")

        domain_controllers = []
        _domain_controllers = d.pop("domainControllers")
        for domain_controllers_item_data in _domain_controllers:
            domain_controllers_item = (
                ActiveDirectoryForestProtectingJobDcModel.from_dict(
                    domain_controllers_item_data
                )
            )

            domain_controllers.append(domain_controllers_item)

        active_directory_forest_protecting_job_model = cls(
            job_id=job_id,
            job_name=job_name,
            domain_controllers=domain_controllers,
        )

        active_directory_forest_protecting_job_model.additional_properties = d
        return active_directory_forest_protecting_job_model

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
