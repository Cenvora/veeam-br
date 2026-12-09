from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_job_type import EJobType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_policy_schedule_model import CdpPolicyScheduleModel
    from ..models.replica_job_re_ip_rules_model import ReplicaJobReIpRulesModel
    from ..models.v_sphere_cdp_guest_processing_model import (
        VSphereCdpGuestProcessingModel,
    )
    from ..models.v_sphere_cdp_policy_settings_model import (
        VSphereCdpPolicySettingsModel,
    )
    from ..models.v_sphere_cdp_policy_virtual_machines_model import (
        VSphereCdpPolicyVirtualMachinesModel,
    )
    from ..models.v_sphere_replica_job_destination_model import (
        VSphereReplicaJobDestinationModel,
    )
    from ..models.v_sphere_replica_job_network_mapping_model import (
        VSphereReplicaJobNetworkMappingModel,
    )
    from ..models.v_sphere_replica_seeding_model import VSphereReplicaSeedingModel


T = TypeVar("T", bound="VSphereCdpPolicyModel")


@_attrs_define
class VSphereCdpPolicyModel:
    """Continuous data protection (CDP) policy for VMware vSphere VMs.

    Attributes:
        id (UUID): Job ID.
        name (str): Name of the job.
        type_ (EJobType): Type of the job.
        description (str): Description of the CDP policy.
        virtual_machines (VSphereCdpPolicyVirtualMachinesModel): Included and excluded objects for the VMware vSphere
            CDP policy.
        destination (VSphereReplicaJobDestinationModel): Replica destination&#58; target host or cluster, target
            resource pool, target folder, target datastore and mapping rules.
        is_disabled (bool | Unset): If `true`, the job is disabled.
        network (list[VSphereReplicaJobNetworkMappingModel] | Unset): Array of mapping rules for networks. Mapping rules
            are used if destination site networks do not match your production site networks.
        re_ip (ReplicaJobReIpRulesModel | Unset): Re-IP rules that map IPs in the production site to IPs in the disaster
            recovery site.
        seeding (VSphereReplicaSeedingModel | Unset): Replica seeding and mapping settings.
        policy_settings (VSphereCdpPolicySettingsModel | Unset): VMware vSphere CDP policy settings.
        schedule (CdpPolicyScheduleModel | Unset): CDP policy schedule options.
        guest_processing (VSphereCdpGuestProcessingModel | Unset): Guest processing settings for VMware vSphere CDP
            policies.
    """

    id: UUID
    name: str
    type_: EJobType
    description: str
    virtual_machines: VSphereCdpPolicyVirtualMachinesModel
    destination: VSphereReplicaJobDestinationModel
    is_disabled: bool | Unset = UNSET
    network: list[VSphereReplicaJobNetworkMappingModel] | Unset = UNSET
    re_ip: ReplicaJobReIpRulesModel | Unset = UNSET
    seeding: VSphereReplicaSeedingModel | Unset = UNSET
    policy_settings: VSphereCdpPolicySettingsModel | Unset = UNSET
    schedule: CdpPolicyScheduleModel | Unset = UNSET
    guest_processing: VSphereCdpGuestProcessingModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        description = self.description

        virtual_machines = self.virtual_machines.to_dict()

        destination = self.destination.to_dict()

        is_disabled = self.is_disabled

        network: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = []
            for network_item_data in self.network:
                network_item = network_item_data.to_dict()
                network.append(network_item)

        re_ip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.re_ip, Unset):
            re_ip = self.re_ip.to_dict()

        seeding: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seeding, Unset):
            seeding = self.seeding.to_dict()

        policy_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy_settings, Unset):
            policy_settings = self.policy_settings.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        guest_processing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.guest_processing, Unset):
            guest_processing = self.guest_processing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "description": description,
                "virtualMachines": virtual_machines,
                "destination": destination,
            }
        )
        if is_disabled is not UNSET:
            field_dict["isDisabled"] = is_disabled
        if network is not UNSET:
            field_dict["network"] = network
        if re_ip is not UNSET:
            field_dict["reIp"] = re_ip
        if seeding is not UNSET:
            field_dict["seeding"] = seeding
        if policy_settings is not UNSET:
            field_dict["policySettings"] = policy_settings
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if guest_processing is not UNSET:
            field_dict["guestProcessing"] = guest_processing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_policy_schedule_model import CdpPolicyScheduleModel
        from ..models.replica_job_re_ip_rules_model import ReplicaJobReIpRulesModel
        from ..models.v_sphere_cdp_guest_processing_model import (
            VSphereCdpGuestProcessingModel,
        )
        from ..models.v_sphere_cdp_policy_settings_model import (
            VSphereCdpPolicySettingsModel,
        )
        from ..models.v_sphere_cdp_policy_virtual_machines_model import (
            VSphereCdpPolicyVirtualMachinesModel,
        )
        from ..models.v_sphere_replica_job_destination_model import (
            VSphereReplicaJobDestinationModel,
        )
        from ..models.v_sphere_replica_job_network_mapping_model import (
            VSphereReplicaJobNetworkMappingModel,
        )
        from ..models.v_sphere_replica_seeding_model import VSphereReplicaSeedingModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = EJobType(d.pop("type"))

        description = d.pop("description")

        virtual_machines = VSphereCdpPolicyVirtualMachinesModel.from_dict(
            d.pop("virtualMachines")
        )

        destination = VSphereReplicaJobDestinationModel.from_dict(d.pop("destination"))

        is_disabled = d.pop("isDisabled", UNSET)

        _network = d.pop("network", UNSET)
        network: list[VSphereReplicaJobNetworkMappingModel] | Unset = UNSET
        if _network is not UNSET:
            network = []
            for network_item_data in _network:
                network_item = VSphereReplicaJobNetworkMappingModel.from_dict(
                    network_item_data
                )

                network.append(network_item)

        _re_ip = d.pop("reIp", UNSET)
        re_ip: ReplicaJobReIpRulesModel | Unset
        if isinstance(_re_ip, Unset):
            re_ip = UNSET
        else:
            re_ip = ReplicaJobReIpRulesModel.from_dict(_re_ip)

        _seeding = d.pop("seeding", UNSET)
        seeding: VSphereReplicaSeedingModel | Unset
        if isinstance(_seeding, Unset):
            seeding = UNSET
        else:
            seeding = VSphereReplicaSeedingModel.from_dict(_seeding)

        _policy_settings = d.pop("policySettings", UNSET)
        policy_settings: VSphereCdpPolicySettingsModel | Unset
        if isinstance(_policy_settings, Unset):
            policy_settings = UNSET
        else:
            policy_settings = VSphereCdpPolicySettingsModel.from_dict(_policy_settings)

        _schedule = d.pop("schedule", UNSET)
        schedule: CdpPolicyScheduleModel | Unset
        if isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = CdpPolicyScheduleModel.from_dict(_schedule)

        _guest_processing = d.pop("guestProcessing", UNSET)
        guest_processing: VSphereCdpGuestProcessingModel | Unset
        if isinstance(_guest_processing, Unset):
            guest_processing = UNSET
        else:
            guest_processing = VSphereCdpGuestProcessingModel.from_dict(
                _guest_processing
            )

        v_sphere_cdp_policy_model = cls(
            id=id,
            name=name,
            type_=type_,
            description=description,
            virtual_machines=virtual_machines,
            destination=destination,
            is_disabled=is_disabled,
            network=network,
            re_ip=re_ip,
            seeding=seeding,
            policy_settings=policy_settings,
            schedule=schedule,
            guest_processing=guest_processing,
        )

        v_sphere_cdp_policy_model.additional_properties = d
        return v_sphere_cdp_policy_model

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
