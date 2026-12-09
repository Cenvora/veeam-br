from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CloudBrowserRequestOptions")


@_attrs_define
class CloudBrowserRequestOptions:
    """Options for cloud browser request.

    Attributes:
        reset_cache (bool | Unset): If `true`, the cache will be reset for this request. Resetting the cache slows down
            request processing, but it allows you to get up-to-date data.
        exclude_folders (bool | Unset): If `true`, the response contains buckets and containers without folders, which
            reduces the response time. Use this option to get the list of buckets, then get folders of the selected bucket
            with `filters.bucketName` (`filters.containerName` for Microsoft Azure Blob storage). The option applies to the
            `AmazonS3`, `GoogleCloud`, `S3Compatible`, `IBMCloud`, `WasabiCloud` and `AzureBlob` service types. For other
            service types, Veeam Backup & Replication ignores the option.
    """

    reset_cache: bool | Unset = UNSET
    exclude_folders: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reset_cache = self.reset_cache

        exclude_folders = self.exclude_folders

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reset_cache is not UNSET:
            field_dict["resetCache"] = reset_cache
        if exclude_folders is not UNSET:
            field_dict["excludeFolders"] = exclude_folders

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reset_cache = d.pop("resetCache", UNSET)

        exclude_folders = d.pop("excludeFolders", UNSET)

        cloud_browser_request_options = cls(
            reset_cache=reset_cache,
            exclude_folders=exclude_folders,
        )

        cloud_browser_request_options.additional_properties = d
        return cloud_browser_request_options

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
