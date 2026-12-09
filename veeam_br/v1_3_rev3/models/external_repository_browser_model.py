from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.external_repository_browser_folder_model import (
        ExternalRepositoryBrowserFolderModel,
    )


T = TypeVar("T", bound="ExternalRepositoryBrowserModel")


@_attrs_define
class ExternalRepositoryBrowserModel:
    """Storage folders that can be added as external repositories.

    Attributes:
        folders (list[ExternalRepositoryBrowserFolderModel]): Array of folders that already contain Veeam Backup for
            AWS, Microsoft Azure or Google Cloud repository data. The array is empty if the bucket or container has no such
            folders.
    """

    folders: list[ExternalRepositoryBrowserFolderModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        folders = []
        for folders_item_data in self.folders:
            folders_item = folders_item_data.to_dict()
            folders.append(folders_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "folders": folders,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.external_repository_browser_folder_model import (
            ExternalRepositoryBrowserFolderModel,
        )

        d = dict(src_dict)
        folders = []
        _folders = d.pop("folders")
        for folders_item_data in _folders:
            folders_item = ExternalRepositoryBrowserFolderModel.from_dict(
                folders_item_data
            )

            folders.append(folders_item)

        external_repository_browser_model = cls(
            folders=folders,
        )

        external_repository_browser_model.additional_properties = d
        return external_repository_browser_model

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
