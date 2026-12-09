from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType

T = TypeVar("T", bound="ExportOmittedRepositoryModel")


@_attrs_define
class ExportOmittedRepositoryModel:
    """Backup repository that the export did not include because configuration export does not support its type.

    Attributes:
        id (UUID): Backup repository ID.
        name (str): Backup repository name.
        type_ (ERepositoryType): Repository type.
    """

    id: UUID
    name: str
    type_: ERepositoryType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        export_omitted_repository_model = cls(
            id=id,
            name=name,
            type_=type_,
        )

        export_omitted_repository_model.additional_properties = d
        return export_omitted_repository_model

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
