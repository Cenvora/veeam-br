from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_proxy_type import EProxyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worker_proxy_settings_model import WorkerProxySettingsModel


T = TypeVar("T", bound="RedHatOpenStackProxySpec")


@_attrs_define
class RedHatOpenStackProxySpec:
    """Settings for Red Hat OpenStack worker.

    Attributes:
        description (str): Description of the backup proxy.
        type_ (EProxyType): Type of backup proxy.
        worker (WorkerProxySettingsModel): Platform worker settings.
        start_test_session (bool | Unset): If `true`, Veeam Backup & Replication tests the worker right after the worker
            is added: deploys the worker VM and checks the connection. If `false`, Veeam Backup & Replication only adds the
            worker. To deploy the worker later, run the [Test Worker](Proxies#operation/TestProxy) request. Default: False.
    """

    description: str
    type_: EProxyType
    worker: WorkerProxySettingsModel
    start_test_session: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        type_ = self.type_.value

        worker = self.worker.to_dict()

        start_test_session = self.start_test_session

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "description": description,
                "type": type_,
                "worker": worker,
            }
        )
        if start_test_session is not UNSET:
            field_dict["startTestSession"] = start_test_session

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.worker_proxy_settings_model import WorkerProxySettingsModel

        d = dict(src_dict)
        description = d.pop("description")

        type_ = EProxyType(d.pop("type"))

        worker = WorkerProxySettingsModel.from_dict(d.pop("worker"))

        start_test_session = d.pop("startTestSession", UNSET)

        red_hat_open_stack_proxy_spec = cls(
            description=description,
            type_=type_,
            worker=worker,
            start_test_session=start_test_session,
        )

        red_hat_open_stack_proxy_spec.additional_properties = d
        return red_hat_open_stack_proxy_spec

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
