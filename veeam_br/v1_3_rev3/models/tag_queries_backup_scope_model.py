from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_scope_workload_type import EInventoryScopeWorkloadType

if TYPE_CHECKING:
    from ..models.tag_query_backup_scope_model import TagQueryBackupScopeModel


T = TypeVar("T", bound="TagQueriesBackupScopeModel")


@_attrs_define
class TagQueriesBackupScopeModel:
    """Tag query backup scope.

    Attributes:
        type_ (EInventoryScopeWorkloadType): Workload type.
        queries (list[TagQueryBackupScopeModel]): Array of tag queries.
    """

    type_: EInventoryScopeWorkloadType
    queries: list[TagQueryBackupScopeModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        queries = []
        for queries_item_data in self.queries:
            queries_item = queries_item_data.to_dict()
            queries.append(queries_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "queries": queries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tag_query_backup_scope_model import TagQueryBackupScopeModel

        d = dict(src_dict)
        type_ = EInventoryScopeWorkloadType(d.pop("type"))

        queries = []
        _queries = d.pop("queries")
        for queries_item_data in _queries:
            queries_item = TagQueryBackupScopeModel.from_dict(queries_item_data)

            queries.append(queries_item)

        tag_queries_backup_scope_model = cls(
            type_=type_,
            queries=queries,
        )

        tag_queries_backup_scope_model.additional_properties = d
        return tag_queries_backup_scope_model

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
