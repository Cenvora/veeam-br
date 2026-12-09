from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FlrInitCompareModeResult")


@_attrs_define
class FlrInitCompareModeResult:
    """Result of initializing the compare mode for a file restore session.

    Attributes:
        is_initialized (bool): If `true`, the compare mode has been initialized. If `false`, the initialization has
            failed. For details, see the `errorMessage` property.
        is_credentials_needed (bool): If `true`, you must specify credentials for the original machine to initialize the
            compare mode.
        error_message (str): Error message that describes why Veeam Backup & Replication could not initialize the
            compare mode. The message is empty if `isInitialized` is `true`.
    """

    is_initialized: bool
    is_credentials_needed: bool
    error_message: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_initialized = self.is_initialized

        is_credentials_needed = self.is_credentials_needed

        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isInitialized": is_initialized,
                "isCredentialsNeeded": is_credentials_needed,
                "errorMessage": error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_initialized = d.pop("isInitialized")

        is_credentials_needed = d.pop("isCredentialsNeeded")

        error_message = d.pop("errorMessage")

        flr_init_compare_mode_result = cls(
            is_initialized=is_initialized,
            is_credentials_needed=is_credentials_needed,
            error_message=error_message,
        )

        flr_init_compare_mode_result.additional_properties = d
        return flr_init_compare_mode_result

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
