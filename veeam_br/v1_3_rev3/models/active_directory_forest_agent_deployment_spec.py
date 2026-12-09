from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestAgentDeploymentSpec")


@_attrs_define
class ActiveDirectoryForestAgentDeploymentSpec:
    """Settings for automatic installation of Veeam Agent on unprotected domain controllers that are not mapped or are
    mapped to physical machines. Veeam Backup & Replication installs Veeam Agent only if `catchAllJobs.jobs` contains a
    job of the `Agent` platform. After Veeam Agent is installed, the domain controller is mapped as a physical machine
    and added to the Veeam Agent backup job.

        Attributes:
            auto_install (bool | Unset): If `true`, Veeam Backup & Replication automatically installs Veeam Agent on
                unprotected domain controllers that are not mapped or are mapped to physical machines, and adds them to a Veeam
                Agent backup job. Veeam Backup & Replication installs Veeam Agent only if `catchAllJobs.jobs` contains a job of
                the `Agent` platform. By default, Veeam Agent is not installed.
            credentials_id (UUID | Unset): ID of the standard credentials record used to install Veeam Agent. The account
                must have administrator privileges on the domain controllers. Required if `autoInstall` is `true`. Veeam Backup
                & Replication uses the `credentialsId` credentials of the forest only to connect to Active Directory, not to
                install Veeam Agent. To get the ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
    """

    auto_install: bool | Unset = UNSET
    credentials_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        auto_install = self.auto_install

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if auto_install is not UNSET:
            field_dict["autoInstall"] = auto_install
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auto_install = d.pop("autoInstall", UNSET)

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        active_directory_forest_agent_deployment_spec = cls(
            auto_install=auto_install,
            credentials_id=credentials_id,
        )

        active_directory_forest_agent_deployment_spec.additional_properties = d
        return active_directory_forest_agent_deployment_spec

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
