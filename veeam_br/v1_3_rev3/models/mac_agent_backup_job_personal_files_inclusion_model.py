from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MacAgentBackupJobPersonalFilesInclusionModel")


@_attrs_define
class MacAgentBackupJobPersonalFilesInclusionModel:
    """User profile folders that you want to include in the backup scope.

    Attributes:
        desktop (bool | Unset): If `true`, the `Desktop` folder is included in the backup scope.
        documents (bool | Unset): If `true`, the `Documents` folder is included in the backup scope.
        downloads (bool | Unset): If `true`, the `Downloads` folder is included in the backup scope.
        movies (bool | Unset): If `true`, the `Movies` folder is included in the backup scope.
        music (bool | Unset): If `true`, the `Music` folder is included in the backup scope.
        pictures (bool | Unset): If `true`, the `Pictures` folder is included in the backup scope.
        shared_public (bool | Unset): If `true`, the shared `Public` folder is included in the backup scope.
        applications (bool | Unset): If `true`, the `Applications` folder of the user is included in the backup scope.
        library (bool | Unset): If `true`, the `Library` folder of the user is included in the backup scope.
        other (bool | Unset): If `true`, all other data of the user profile is included in the backup scope.
    """

    desktop: bool | Unset = UNSET
    documents: bool | Unset = UNSET
    downloads: bool | Unset = UNSET
    movies: bool | Unset = UNSET
    music: bool | Unset = UNSET
    pictures: bool | Unset = UNSET
    shared_public: bool | Unset = UNSET
    applications: bool | Unset = UNSET
    library: bool | Unset = UNSET
    other: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        desktop = self.desktop

        documents = self.documents

        downloads = self.downloads

        movies = self.movies

        music = self.music

        pictures = self.pictures

        shared_public = self.shared_public

        applications = self.applications

        library = self.library

        other = self.other

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if desktop is not UNSET:
            field_dict["desktop"] = desktop
        if documents is not UNSET:
            field_dict["documents"] = documents
        if downloads is not UNSET:
            field_dict["downloads"] = downloads
        if movies is not UNSET:
            field_dict["movies"] = movies
        if music is not UNSET:
            field_dict["music"] = music
        if pictures is not UNSET:
            field_dict["pictures"] = pictures
        if shared_public is not UNSET:
            field_dict["sharedPublic"] = shared_public
        if applications is not UNSET:
            field_dict["applications"] = applications
        if library is not UNSET:
            field_dict["library"] = library
        if other is not UNSET:
            field_dict["other"] = other

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        desktop = d.pop("desktop", UNSET)

        documents = d.pop("documents", UNSET)

        downloads = d.pop("downloads", UNSET)

        movies = d.pop("movies", UNSET)

        music = d.pop("music", UNSET)

        pictures = d.pop("pictures", UNSET)

        shared_public = d.pop("sharedPublic", UNSET)

        applications = d.pop("applications", UNSET)

        library = d.pop("library", UNSET)

        other = d.pop("other", UNSET)

        mac_agent_backup_job_personal_files_inclusion_model = cls(
            desktop=desktop,
            documents=documents,
            downloads=downloads,
            movies=movies,
            music=music,
            pictures=pictures,
            shared_public=shared_public,
            applications=applications,
            library=library,
            other=other,
        )

        mac_agent_backup_job_personal_files_inclusion_model.additional_properties = d
        return mac_agent_backup_job_personal_files_inclusion_model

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
