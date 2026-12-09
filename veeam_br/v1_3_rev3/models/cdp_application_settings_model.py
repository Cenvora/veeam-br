from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_script_settings_model import BackupScriptSettingsModel
    from ..models.cdp_general_settings_model import CdpGeneralSettingsModel
    from ..models.cdp_oracle_settings_model import CdpOracleSettingsModel
    from ..models.cdp_postgre_sql_settings_model import CdpPostgreSQLSettingsModel
    from ..models.cdp_sql_settings_model import CdpSQLSettingsModel
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="CdpApplicationSettingsModel")


@_attrs_define
class CdpApplicationSettingsModel:
    """Application processing settings for an object of the CDP policy.

    Attributes:
        vm_object (InventoryObjectModel): Inventory object properties.
        general (CdpGeneralSettingsModel): General application-aware processing settings.
        sql (CdpSQLSettingsModel | Unset): Microsoft SQL Server application processing settings.
        oracle (CdpOracleSettingsModel | Unset): Oracle application processing settings.
        postgre_sql (CdpPostgreSQLSettingsModel | Unset): PostgreSQL application processing settings.
        scripts (BackupScriptSettingsModel | Unset): Pre-freeze and post-thaw scripts.
    """

    vm_object: InventoryObjectModel
    general: CdpGeneralSettingsModel
    sql: CdpSQLSettingsModel | Unset = UNSET
    oracle: CdpOracleSettingsModel | Unset = UNSET
    postgre_sql: CdpPostgreSQLSettingsModel | Unset = UNSET
    scripts: BackupScriptSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vm_object = self.vm_object.to_dict()

        general = self.general.to_dict()

        sql: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sql, Unset):
            sql = self.sql.to_dict()

        oracle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.oracle, Unset):
            oracle = self.oracle.to_dict()

        postgre_sql: dict[str, Any] | Unset = UNSET
        if not isinstance(self.postgre_sql, Unset):
            postgre_sql = self.postgre_sql.to_dict()

        scripts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scripts, Unset):
            scripts = self.scripts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vmObject": vm_object,
                "general": general,
            }
        )
        if sql is not UNSET:
            field_dict["sql"] = sql
        if oracle is not UNSET:
            field_dict["oracle"] = oracle
        if postgre_sql is not UNSET:
            field_dict["postgreSQL"] = postgre_sql
        if scripts is not UNSET:
            field_dict["scripts"] = scripts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_script_settings_model import BackupScriptSettingsModel
        from ..models.cdp_general_settings_model import CdpGeneralSettingsModel
        from ..models.cdp_oracle_settings_model import CdpOracleSettingsModel
        from ..models.cdp_postgre_sql_settings_model import CdpPostgreSQLSettingsModel
        from ..models.cdp_sql_settings_model import CdpSQLSettingsModel
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        vm_object = InventoryObjectModel.from_dict(d.pop("vmObject"))

        general = CdpGeneralSettingsModel.from_dict(d.pop("general"))

        _sql = d.pop("sql", UNSET)
        sql: CdpSQLSettingsModel | Unset
        if isinstance(_sql, Unset):
            sql = UNSET
        else:
            sql = CdpSQLSettingsModel.from_dict(_sql)

        _oracle = d.pop("oracle", UNSET)
        oracle: CdpOracleSettingsModel | Unset
        if isinstance(_oracle, Unset):
            oracle = UNSET
        else:
            oracle = CdpOracleSettingsModel.from_dict(_oracle)

        _postgre_sql = d.pop("postgreSQL", UNSET)
        postgre_sql: CdpPostgreSQLSettingsModel | Unset
        if isinstance(_postgre_sql, Unset):
            postgre_sql = UNSET
        else:
            postgre_sql = CdpPostgreSQLSettingsModel.from_dict(_postgre_sql)

        _scripts = d.pop("scripts", UNSET)
        scripts: BackupScriptSettingsModel | Unset
        if isinstance(_scripts, Unset):
            scripts = UNSET
        else:
            scripts = BackupScriptSettingsModel.from_dict(_scripts)

        cdp_application_settings_model = cls(
            vm_object=vm_object,
            general=general,
            sql=sql,
            oracle=oracle,
            postgre_sql=postgre_sql,
            scripts=scripts,
        )

        cdp_application_settings_model.additional_properties = d
        return cdp_application_settings_model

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
