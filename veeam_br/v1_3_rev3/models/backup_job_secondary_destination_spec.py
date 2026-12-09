from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_backup_job_secondary_destination_type import (
    EBackupJobSecondaryDestinationType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.snapshot_immutability_model import SnapshotImmutabilityModel
    from ..models.snapshot_retention_model import SnapshotRetentionModel


T = TypeVar("T", bound="BackupJobSecondaryDestinationSpec")


@_attrs_define
class BackupJobSecondaryDestinationSpec:
    """Secondary destination of a backup job.

    Attributes:
        type_ (EBackupJobSecondaryDestinationType): Secondary destination type.
        feature_id (UUID): Storage feature ID.
        use_as_data_source (bool | Unset): If `true`, the secondary destination is used as the data source.
        retention (SnapshotRetentionModel | Unset): Snapshot retention policy.
        immutability (SnapshotImmutabilityModel | Unset): Snapshot immutability settings.
    """

    type_: EBackupJobSecondaryDestinationType
    feature_id: UUID
    use_as_data_source: bool | Unset = UNSET
    retention: SnapshotRetentionModel | Unset = UNSET
    immutability: SnapshotImmutabilityModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        feature_id = str(self.feature_id)

        use_as_data_source = self.use_as_data_source

        retention: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention, Unset):
            retention = self.retention.to_dict()

        immutability: dict[str, Any] | Unset = UNSET
        if not isinstance(self.immutability, Unset):
            immutability = self.immutability.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "featureId": feature_id,
            }
        )
        if use_as_data_source is not UNSET:
            field_dict["useAsDataSource"] = use_as_data_source
        if retention is not UNSET:
            field_dict["retention"] = retention
        if immutability is not UNSET:
            field_dict["immutability"] = immutability

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.snapshot_immutability_model import SnapshotImmutabilityModel
        from ..models.snapshot_retention_model import SnapshotRetentionModel

        d = dict(src_dict)
        type_ = EBackupJobSecondaryDestinationType(d.pop("type"))

        feature_id = UUID(d.pop("featureId"))

        use_as_data_source = d.pop("useAsDataSource", UNSET)

        _retention = d.pop("retention", UNSET)
        retention: SnapshotRetentionModel | Unset
        if isinstance(_retention, Unset):
            retention = UNSET
        else:
            retention = SnapshotRetentionModel.from_dict(_retention)

        _immutability = d.pop("immutability", UNSET)
        immutability: SnapshotImmutabilityModel | Unset
        if isinstance(_immutability, Unset):
            immutability = UNSET
        else:
            immutability = SnapshotImmutabilityModel.from_dict(_immutability)

        backup_job_secondary_destination_spec = cls(
            type_=type_,
            feature_id=feature_id,
            use_as_data_source=use_as_data_source,
            retention=retention,
            immutability=immutability,
        )

        backup_job_secondary_destination_spec.additional_properties = d
        return backup_job_secondary_destination_spec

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
