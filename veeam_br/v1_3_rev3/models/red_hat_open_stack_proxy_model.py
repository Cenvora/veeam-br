from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_proxy_type import EProxyType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worker_proxy_settings_model import WorkerProxySettingsModel


T = TypeVar("T", bound="RedHatOpenStackProxyModel")


@_attrs_define
class RedHatOpenStackProxyModel:
    """Red Hat OpenStack worker.

    Attributes:
        id (UUID): Backup proxy ID.
        name (str): Name of the backup proxy.
        description (str): Description of the backup proxy.
        type_ (EProxyType): Type of backup proxy.
        worker (WorkerProxySettingsModel): Platform worker settings.
        status (str | Unset): Current worker status.
    """

    id: UUID
    name: str
    description: str
    type_: EProxyType
    worker: WorkerProxySettingsModel
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        description = self.description

        type_ = self.type_.value

        worker = self.worker.to_dict()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "type": type_,
                "worker": worker,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.worker_proxy_settings_model import WorkerProxySettingsModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description")

        type_ = EProxyType(d.pop("type"))

        worker = WorkerProxySettingsModel.from_dict(d.pop("worker"))

        status = d.pop("status", UNSET)

        red_hat_open_stack_proxy_model = cls(
            id=id,
            name=name,
            description=description,
            type_=type_,
            worker=worker,
            status=status,
        )

        red_hat_open_stack_proxy_model.additional_properties = d
        return red_hat_open_stack_proxy_model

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
