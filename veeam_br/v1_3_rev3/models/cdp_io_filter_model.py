from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_io_filter_action import ECdpIoFilterAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpIoFilterModel")


@_attrs_define
class CdpIoFilterModel:
    """CDP I/O filter status of a VMware vSphere cluster.

    Attributes:
        cluster_name (str): Cluster display name.
        cluster_ref (str): VMware vSphere managed object reference ID of the cluster. Example: domain-c7.
        is_installed (bool): If `true`, the Veeam CDP I/O filter is installed on the cluster.
        is_up_to_date (bool): If `true`, the installed filter version matches the distribution version.
        is_another_coordinator_host (bool): If `true`, the filter is managed by a different backup server.
        allowed_actions (list[ECdpIoFilterAction]): Array of actions that you can perform on the I/O filter of the
            cluster. The array is empty if no actions are allowed.
        installed_version (None | str | Unset): Installed filter version. The value is `null` if the filter is not
            installed.
        unavailable_host_names (list[str] | None | Unset): Names of ESXi hosts within the cluster that were unavailable
            during discovery. The value is `null` if all hosts are available.
    """

    cluster_name: str
    cluster_ref: str
    is_installed: bool
    is_up_to_date: bool
    is_another_coordinator_host: bool
    allowed_actions: list[ECdpIoFilterAction]
    installed_version: None | str | Unset = UNSET
    unavailable_host_names: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_name = self.cluster_name

        cluster_ref = self.cluster_ref

        is_installed = self.is_installed

        is_up_to_date = self.is_up_to_date

        is_another_coordinator_host = self.is_another_coordinator_host

        allowed_actions = []
        for allowed_actions_item_data in self.allowed_actions:
            allowed_actions_item = allowed_actions_item_data.value
            allowed_actions.append(allowed_actions_item)

        installed_version: None | str | Unset
        if isinstance(self.installed_version, Unset):
            installed_version = UNSET
        else:
            installed_version = self.installed_version

        unavailable_host_names: list[str] | None | Unset
        if isinstance(self.unavailable_host_names, Unset):
            unavailable_host_names = UNSET
        elif isinstance(self.unavailable_host_names, list):
            unavailable_host_names = self.unavailable_host_names

        else:
            unavailable_host_names = self.unavailable_host_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "clusterName": cluster_name,
                "clusterRef": cluster_ref,
                "isInstalled": is_installed,
                "isUpToDate": is_up_to_date,
                "isAnotherCoordinatorHost": is_another_coordinator_host,
                "allowedActions": allowed_actions,
            }
        )
        if installed_version is not UNSET:
            field_dict["installedVersion"] = installed_version
        if unavailable_host_names is not UNSET:
            field_dict["unavailableHostNames"] = unavailable_host_names

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cluster_name = d.pop("clusterName")

        cluster_ref = d.pop("clusterRef")

        is_installed = d.pop("isInstalled")

        is_up_to_date = d.pop("isUpToDate")

        is_another_coordinator_host = d.pop("isAnotherCoordinatorHost")

        allowed_actions = []
        _allowed_actions = d.pop("allowedActions")
        for allowed_actions_item_data in _allowed_actions:
            allowed_actions_item = ECdpIoFilterAction(allowed_actions_item_data)

            allowed_actions.append(allowed_actions_item)

        def _parse_installed_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        installed_version = _parse_installed_version(d.pop("installedVersion", UNSET))

        def _parse_unavailable_host_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unavailable_host_names_type_0 = cast(list[str], data)

                return unavailable_host_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        unavailable_host_names = _parse_unavailable_host_names(
            d.pop("unavailableHostNames", UNSET)
        )

        cdp_io_filter_model = cls(
            cluster_name=cluster_name,
            cluster_ref=cluster_ref,
            is_installed=is_installed,
            is_up_to_date=is_up_to_date,
            is_another_coordinator_host=is_another_coordinator_host,
            allowed_actions=allowed_actions,
            installed_version=installed_version,
            unavailable_host_names=unavailable_host_names,
        )

        cdp_io_filter_model.additional_properties = d
        return cdp_io_filter_model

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
