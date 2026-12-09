from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentRecoveryApplianceDriverUploadResult")


@_attrs_define
class AgentRecoveryApplianceDriverUploadResult:
    """Result of uploading a driver package to the backup server for an agent recovery appliance.

    Attributes:
        upload_id (UUID): ID of the staged driver package. Specify this ID to install the uploaded package on the agent
            recovery appliance.
        file_names (list[str]): Array of file names extracted from the uploaded driver package.
        is_complete (bool): If `true`, the uploaded archive contains all files that the INF file in the package
            references. If `false`, some referenced files are missing (see `missingFiles`). Veeam Backup & Replication
            stages the package regardless of this value. The agent recovery appliance validates the driver when the driver
            is installed.
        missing_files (list[str]): Array of file names that are referenced by the INF file in the package but are
            missing from the uploaded archive.
    """

    upload_id: UUID
    file_names: list[str]
    is_complete: bool
    missing_files: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        upload_id = str(self.upload_id)

        file_names = self.file_names

        is_complete = self.is_complete

        missing_files = self.missing_files

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uploadId": upload_id,
                "fileNames": file_names,
                "isComplete": is_complete,
                "missingFiles": missing_files,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upload_id = UUID(d.pop("uploadId"))

        file_names = cast(list[str], d.pop("fileNames"))

        is_complete = d.pop("isComplete")

        missing_files = cast(list[str], d.pop("missingFiles"))

        agent_recovery_appliance_driver_upload_result = cls(
            upload_id=upload_id,
            file_names=file_names,
            is_complete=is_complete,
            missing_files=missing_files,
        )

        agent_recovery_appliance_driver_upload_result.additional_properties = d
        return agent_recovery_appliance_driver_upload_result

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
