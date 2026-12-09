from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pagination_result import PaginationResult
    from ..models.unstructured_data_object_restore_point_model import (
        UnstructuredDataObjectRestorePointModel,
    )


T = TypeVar("T", bound="UnstructuredDataObjectRestorePointsResult")


@_attrs_define
class UnstructuredDataObjectRestorePointsResult:
    """Restore points of an unstructured data backup object.

    Attributes:
        data (list[UnstructuredDataObjectRestorePointModel]): Array of restore points.
        pagination (PaginationResult): Pagination settings.
    """

    data: list[UnstructuredDataObjectRestorePointModel]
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
        from ..models.unstructured_data_object_restore_point_model import (
            UnstructuredDataObjectRestorePointModel,
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = UnstructuredDataObjectRestorePointModel.from_dict(
                data_item_data
            )

            data.append(data_item)

        pagination = PaginationResult.from_dict(d.pop("pagination"))

        unstructured_data_object_restore_points_result = cls(
            data=data,
            pagination=pagination,
        )

        unstructured_data_object_restore_points_result.additional_properties = d
        return unstructured_data_object_restore_points_result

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
