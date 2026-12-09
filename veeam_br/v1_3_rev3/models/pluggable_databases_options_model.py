from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_pluggable_databases_processing_mode import (
    EPluggableDatabasesProcessingMode,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PluggableDatabasesOptionsModel")


@_attrs_define
class PluggableDatabasesOptionsModel:
    """Oracle pluggable database (PDB) processing scope of a container database. If you change the processing mode, Veeam
    Backup & Replication keeps both lists of PDB names but applies only the list that matches `processingMode`.

        Attributes:
            processing_mode (EPluggableDatabasesProcessingMode): Scope of Oracle pluggable database (PDB) processing within
                a container database.
            included_databases (list[str] | Unset): Names of the PDBs to process. The value applies only if `processingMode`
                is `SelectedOnly`.
            excluded_databases (list[str] | Unset): Names of the PDBs to skip. The value applies only if `processingMode` is
                `AllExceptSelected`.
    """

    processing_mode: EPluggableDatabasesProcessingMode
    included_databases: list[str] | Unset = UNSET
    excluded_databases: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        processing_mode = self.processing_mode.value

        included_databases: list[str] | Unset = UNSET
        if not isinstance(self.included_databases, Unset):
            included_databases = self.included_databases

        excluded_databases: list[str] | Unset = UNSET
        if not isinstance(self.excluded_databases, Unset):
            excluded_databases = self.excluded_databases

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "processingMode": processing_mode,
            }
        )
        if included_databases is not UNSET:
            field_dict["includedDatabases"] = included_databases
        if excluded_databases is not UNSET:
            field_dict["excludedDatabases"] = excluded_databases

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        processing_mode = EPluggableDatabasesProcessingMode(d.pop("processingMode"))

        included_databases = cast(list[str], d.pop("includedDatabases", UNSET))

        excluded_databases = cast(list[str], d.pop("excludedDatabases", UNSET))

        pluggable_databases_options_model = cls(
            processing_mode=processing_mode,
            included_databases=included_databases,
            excluded_databases=excluded_databases,
        )

        pluggable_databases_options_model.additional_properties = d
        return pluggable_databases_options_model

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
