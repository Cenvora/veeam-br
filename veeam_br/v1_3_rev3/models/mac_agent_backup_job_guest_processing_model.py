from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mac_agent_backup_application_aware_processing_model import (
        MacAgentBackupApplicationAwareProcessingModel,
    )


T = TypeVar("T", bound="MacAgentBackupJobGuestProcessingModel")


@_attrs_define
class MacAgentBackupJobGuestProcessingModel:
    """Guest processing settings for a Veeam Agent for Mac backup policy. Veeam Agent for Mac supports pre-job and post-job
    scripts for each computer. Guest file system indexing is not available.

        Attributes:
            app_aware_processing (MacAgentBackupApplicationAwareProcessingModel | Unset): Application-aware processing
                settings for a Veeam Agent for Mac backup policy. For Veeam Agent for Mac, application-aware processing includes
                only pre-job and post-job scripts. Processing of databases is not available.
    """

    app_aware_processing: MacAgentBackupApplicationAwareProcessingModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_aware_processing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_aware_processing, Unset):
            app_aware_processing = self.app_aware_processing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_aware_processing is not UNSET:
            field_dict["appAwareProcessing"] = app_aware_processing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mac_agent_backup_application_aware_processing_model import (
            MacAgentBackupApplicationAwareProcessingModel,
        )

        d = dict(src_dict)
        _app_aware_processing = d.pop("appAwareProcessing", UNSET)
        app_aware_processing: MacAgentBackupApplicationAwareProcessingModel | Unset
        if isinstance(_app_aware_processing, Unset):
            app_aware_processing = UNSET
        else:
            app_aware_processing = (
                MacAgentBackupApplicationAwareProcessingModel.from_dict(
                    _app_aware_processing
                )
            )

        mac_agent_backup_job_guest_processing_model = cls(
            app_aware_processing=app_aware_processing,
        )

        mac_agent_backup_job_guest_processing_model.additional_properties = d
        return mac_agent_backup_job_guest_processing_model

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
