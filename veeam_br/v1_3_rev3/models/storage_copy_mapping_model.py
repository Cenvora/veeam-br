from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="StorageCopyMappingModel")


@_attrs_define
class StorageCopyMappingModel:
    """Mapping between a source deduplicating storage repository and a target deduplicating storage repository. The source
    and target repositories must differ and must be either both HPE StoreOnce family repositories or both Dell Data
    Domain repositories. A target scale-out backup repository must use the Data Locality placement policy. You cannot
    specify a mapping that duplicates a mapping of this or another job. Mappings must not form circular chains or
    deliver the same backups to one target repository through different chains.

        Attributes:
            source_repository_id (UUID): ID of the source deduplicating storage repository. To get the ID, run the [Get All
                Repositories](Repositories#operation/GetAllRepositories) request.
            target_repository_id (UUID): ID of the target deduplicating storage repository. To get the ID, run the [Get All
                Repositories](Repositories#operation/GetAllRepositories) request.
    """

    source_repository_id: UUID
    target_repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_repository_id = str(self.source_repository_id)

        target_repository_id = str(self.target_repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sourceRepositoryId": source_repository_id,
                "targetRepositoryId": target_repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_repository_id = UUID(d.pop("sourceRepositoryId"))

        target_repository_id = UUID(d.pop("targetRepositoryId"))

        storage_copy_mapping_model = cls(
            source_repository_id=source_repository_id,
            target_repository_id=target_repository_id,
        )

        storage_copy_mapping_model.additional_properties = d
        return storage_copy_mapping_model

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
