from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoogleCloudStorageProxyApplianceModel")


@_attrs_define
class GoogleCloudStorageProxyApplianceModel:
    """Google Cloud helper appliance.

    Attributes:
        credentials_id (UUID | Unset): ID of the cloud credentials record used to deploy the helper appliance. To remove
            the helper appliance from the repository, set the property to `00000000-0000-0000-0000-000000000000`. If you
            omit the whole `proxyAppliance` object, the repository keeps its current helper appliance. To get the ID, run
            the [Get All Cloud Credentials](Credentials#operation/GetAllCloudCreds) request.
        machine_type (str | Unset): Machine type for the helper appliance.
        network_name (str | Unset): Name of the VPC network where Veeam Backup & Replication launches the helper
            appliance.
        subnet_name (str | Unset): Name of the subnet for the helper appliance.
        shared_vpc_project_id (str | Unset): ID of the Google Cloud project that hosts the shared VPC network of the
            helper appliance. Specify the project if the network and the subnet belong to a project other than the project
            of the account. To move the helper appliance back to the network of the account project, specify an empty
            string. If you omit the property, the repository keeps its current project. If you specify the property, you
            must also specify the machine type, the network and the subnet.
        redirector_port (int | Unset): TCP port used to route requests between the helper appliance and backup
            infrastructure components.
    """

    credentials_id: UUID | Unset = UNSET
    machine_type: str | Unset = UNSET
    network_name: str | Unset = UNSET
    subnet_name: str | Unset = UNSET
    shared_vpc_project_id: str | Unset = UNSET
    redirector_port: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        machine_type = self.machine_type

        network_name = self.network_name

        subnet_name = self.subnet_name

        shared_vpc_project_id = self.shared_vpc_project_id

        redirector_port = self.redirector_port

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if machine_type is not UNSET:
            field_dict["machineType"] = machine_type
        if network_name is not UNSET:
            field_dict["networkName"] = network_name
        if subnet_name is not UNSET:
            field_dict["subnetName"] = subnet_name
        if shared_vpc_project_id is not UNSET:
            field_dict["sharedVpcProjectId"] = shared_vpc_project_id
        if redirector_port is not UNSET:
            field_dict["redirectorPort"] = redirector_port

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        machine_type = d.pop("machineType", UNSET)

        network_name = d.pop("networkName", UNSET)

        subnet_name = d.pop("subnetName", UNSET)

        shared_vpc_project_id = d.pop("sharedVpcProjectId", UNSET)

        redirector_port = d.pop("redirectorPort", UNSET)

        google_cloud_storage_proxy_appliance_model = cls(
            credentials_id=credentials_id,
            machine_type=machine_type,
            network_name=network_name,
            subnet_name=subnet_name,
            shared_vpc_project_id=shared_vpc_project_id,
            redirector_port=redirector_port,
        )

        google_cloud_storage_proxy_appliance_model.additional_properties = d
        return google_cloud_storage_proxy_appliance_model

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
