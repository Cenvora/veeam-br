from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pagination_result import PaginationResult
    from ..models.resource_tag_definition_model import ResourceTagDefinitionModel


T = TypeVar("T", bound="ResourceTagDefinitionsResult")


@_attrs_define
class ResourceTagDefinitionsResult:
    """Details on tag definitions.

    Attributes:
        data (list[ResourceTagDefinitionModel]): Array of tag definitions.
        pagination (PaginationResult): Pagination settings.
    """

    data: list[ResourceTagDefinitionModel]
    pagination: PaginationResult
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "pagination": pagination,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pagination_result import PaginationResult
        from ..models.resource_tag_definition_model import ResourceTagDefinitionModel

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ResourceTagDefinitionModel.from_dict(data_item_data)

            data.append(data_item)

        pagination = PaginationResult.from_dict(d.pop("pagination"))

        resource_tag_definitions_result = cls(
            data=data,
            pagination=pagination,
        )

        resource_tag_definitions_result.additional_properties = d
        return resource_tag_definitions_result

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
