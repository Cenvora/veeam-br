from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_individual_computer_connection_type import (
    EIndividualComputerConnectionType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_credentials_spec import LinuxCredentialsSpec


T = TypeVar("T", bound="IndividualComputerContainerExtendedModel")


@_attrs_define
class IndividualComputerContainerExtendedModel:
    """Individual computer container that can also take over a computer from another protection group.

    Attributes:
        host_name (str): DNS name or IP address of the computer.
        connection_type (EIndividualComputerConnectionType): Authentication method for the protected computer.
        credentials_id (UUID | Unset): Credentials ID. To get the ID, run the [Get All
            Credentials](Credentials#operation/GetAllCreds) request.
        single_use_credentials (LinuxCredentialsSpec | Unset): Settings for single-use credentials.
        move_existing_computer_id (UUID | Unset): Discovered computer ID. Identifies a computer that currently belongs
            to another protection group of the Unmanaged or Pre-Installed Agents type. If you specify this property, Veeam
            Backup & Replication moves the computer to this protection group instead of adding it as a new computer. To get
            the ID, run the [Get Discovered Entities](Agents#operation/GetDiscoveredEntities) request and use the `id` of an
            entity whose `type` is `Computer`.<p>Note: This property is accepted in requests only and is never returned in
            responses. Moving a computer that is managed by a standalone Veeam Agent deletes the backup jobs configured in
            the Veeam Agent UI on that computer.</p>
    """

    host_name: str
    connection_type: EIndividualComputerConnectionType
    credentials_id: UUID | Unset = UNSET
    single_use_credentials: LinuxCredentialsSpec | Unset = UNSET
    move_existing_computer_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host_name = self.host_name

        connection_type = self.connection_type.value

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        single_use_credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.single_use_credentials, Unset):
            single_use_credentials = self.single_use_credentials.to_dict()

        move_existing_computer_id: str | Unset = UNSET
        if not isinstance(self.move_existing_computer_id, Unset):
            move_existing_computer_id = str(self.move_existing_computer_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hostName": host_name,
                "connectionType": connection_type,
            }
        )
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if single_use_credentials is not UNSET:
            field_dict["singleUseCredentials"] = single_use_credentials
        if move_existing_computer_id is not UNSET:
            field_dict["moveExistingComputerId"] = move_existing_computer_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_credentials_spec import LinuxCredentialsSpec

        d = dict(src_dict)
        host_name = d.pop("hostName")

        connection_type = EIndividualComputerConnectionType(d.pop("connectionType"))

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        _single_use_credentials = d.pop("singleUseCredentials", UNSET)
        single_use_credentials: LinuxCredentialsSpec | Unset
        if isinstance(_single_use_credentials, Unset):
            single_use_credentials = UNSET
        else:
            single_use_credentials = LinuxCredentialsSpec.from_dict(
                _single_use_credentials
            )

        _move_existing_computer_id = d.pop("moveExistingComputerId", UNSET)
        move_existing_computer_id: UUID | Unset
        if isinstance(_move_existing_computer_id, Unset):
            move_existing_computer_id = UNSET
        else:
            move_existing_computer_id = UUID(_move_existing_computer_id)

        individual_computer_container_extended_model = cls(
            host_name=host_name,
            connection_type=connection_type,
            credentials_id=credentials_id,
            single_use_credentials=single_use_credentials,
            move_existing_computer_id=move_existing_computer_id,
        )

        individual_computer_container_extended_model.additional_properties = d
        return individual_computer_container_extended_model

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
