from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_external_repository_status import EExternalRepositoryStatus
from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExternalRepositoryStateModel")


@_attrs_define
class ExternalRepositoryStateModel:
    """External repository state.

    Attributes:
        id (UUID): External repository ID.
        name (str): External repository name.
        type_ (ERepositoryType): Repository type.
        status (EExternalRepositoryStatus): Operational status of an external repository.
        used_space_gb (float | None | Unset): Used external repository space in GB.
    """

    id: UUID
    name: str
    type_: ERepositoryType
    status: EExternalRepositoryStatus
    used_space_gb: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_ = self.type_.value

        status = self.status.value

        used_space_gb: float | None | Unset
        if isinstance(self.used_space_gb, Unset):
            used_space_gb = UNSET
        else:
            used_space_gb = self.used_space_gb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "type": type_,
                "status": status,
            }
        )
        if used_space_gb is not UNSET:
            field_dict["usedSpaceGB"] = used_space_gb

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        type_ = ERepositoryType(d.pop("type"))

        status = EExternalRepositoryStatus(d.pop("status"))

        def _parse_used_space_gb(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        used_space_gb = _parse_used_space_gb(d.pop("usedSpaceGB", UNSET))

        external_repository_state_model = cls(
            id=id,
            name=name,
            type_=type_,
            status=status,
            used_space_gb=used_space_gb,
        )

        external_repository_state_model.additional_properties = d
        return external_repository_state_model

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
