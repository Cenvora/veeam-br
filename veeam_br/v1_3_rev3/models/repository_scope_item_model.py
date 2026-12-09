from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_repository_type import ERepositoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RepositoryScopeItemModel")


@_attrs_define
class RepositoryScopeItemModel:
    """Repository scope item. The `repositoryType` property is resolved from the repository and is ignored in a request. It
    is omitted in a response for a repository type that this API version does not describe.

        Attributes:
            repository_id (UUID): Backup repository ID. To get the ID, run the [Get All
                Repositories](Repositories#operation/GetAllRepositories), [Get All Scale-Out Backup
                Repositories](Repositories#operation/GetAllScaleOutRepositories) or [Get All External Repositories](External-
                Repositories#operation/GetAllExternalRepositories) request.
            repository_name (str | Unset): Backup repository name.
            repository_type (ERepositoryType | Unset): Repository type.
    """

    repository_id: UUID
    repository_name: str | Unset = UNSET
    repository_type: ERepositoryType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        repository_name = self.repository_name

        repository_type: str | Unset = UNSET
        if not isinstance(self.repository_type, Unset):
            repository_type = self.repository_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repositoryId": repository_id,
            }
        )
        if repository_name is not UNSET:
            field_dict["repositoryName"] = repository_name
        if repository_type is not UNSET:
            field_dict["repositoryType"] = repository_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = UUID(d.pop("repositoryId"))

        repository_name = d.pop("repositoryName", UNSET)

        _repository_type = d.pop("repositoryType", UNSET)
        repository_type: ERepositoryType | Unset
        if isinstance(_repository_type, Unset):
            repository_type = UNSET
        else:
            repository_type = ERepositoryType(_repository_type)

        repository_scope_item_model = cls(
            repository_id=repository_id,
            repository_name=repository_name,
            repository_type=repository_type,
        )

        repository_scope_item_model.additional_properties = d
        return repository_scope_item_model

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
