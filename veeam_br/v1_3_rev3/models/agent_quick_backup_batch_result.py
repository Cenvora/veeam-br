from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_quick_backup_item_model import AgentQuickBackupItemModel


T = TypeVar("T", bound="AgentQuickBackupBatchResult")


@_attrs_define
class AgentQuickBackupBatchResult:
    """Details on quick backup of agent-managed machines. The response contains one item for each distinct machine
    specified in the request, in the order of the request.

        Attributes:
            data (list[AgentQuickBackupItemModel]): Array of quick backup results of agent-managed machines.
    """

    data: list[AgentQuickBackupItemModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.agent_quick_backup_item_model import AgentQuickBackupItemModel

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = AgentQuickBackupItemModel.from_dict(data_item_data)

            data.append(data_item)

        agent_quick_backup_batch_result = cls(
            data=data,
        )

        agent_quick_backup_batch_result.additional_properties = d
        return agent_quick_backup_batch_result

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
