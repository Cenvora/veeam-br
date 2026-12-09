from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoleModel")


@_attrs_define
class RoleModel:
    """Role details.

    Attributes:
        id (UUID): Role ID. To get the ID, run the [Get All Roles](Users-and-Roles#operation/ViewAllUserRoles) request.
        name (str): Role name.
        description (str | Unset): Role description.
        is_built_in (bool | Unset): If `true`, the role is built-in.
    """

    id: UUID
    name: str
    description: str | Unset = UNSET
    is_built_in: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        description = self.description

        is_built_in = self.is_built_in

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_built_in is not UNSET:
            field_dict["isBuiltIn"] = is_built_in

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        description = d.pop("description", UNSET)

        is_built_in = d.pop("isBuiltIn", UNSET)

        role_model = cls(
            id=id,
            name=name,
            description=description,
            is_built_in=is_built_in,
        )

        role_model.additional_properties = d
        return role_model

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
