from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_email_settings_server_type import EEmailSettingsServerType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.general_options_email_settings_model import (
        GeneralOptionsEmailSettingsModel,
    )


T = TypeVar("T", bound="GeneralOptionsGmailServerSettingsModel")


@_attrs_define
class GeneralOptionsGmailServerSettingsModel:
    """Google Gmail server settings.

    Attributes:
        notifications_enabled (bool): If `true`, email notifications are enabled and the `emailSettings` property is
            required. Default: False.
        mail_server (EEmailSettingsServerType | Unset): Type of mail server.
        email_settings (GeneralOptionsEmailSettingsModel | Unset): Email notification settings.
        app_client_id (str | Unset): Application client ID.
        client_secret (str | Unset): Client secret.
        is_default_app (bool | Unset): If `true`, the built-in Veeam application is used instead of a custom registered
            application.
    """

    notifications_enabled: bool = False
    mail_server: EEmailSettingsServerType | Unset = UNSET
    email_settings: GeneralOptionsEmailSettingsModel | Unset = UNSET
    app_client_id: str | Unset = UNSET
    client_secret: str | Unset = UNSET
    is_default_app: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        notifications_enabled = self.notifications_enabled

        mail_server: str | Unset = UNSET
        if not isinstance(self.mail_server, Unset):
            mail_server = self.mail_server.value

        email_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.email_settings, Unset):
            email_settings = self.email_settings.to_dict()

        app_client_id = self.app_client_id

        client_secret = self.client_secret

        is_default_app = self.is_default_app

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "notificationsEnabled": notifications_enabled,
            }
        )
        if mail_server is not UNSET:
            field_dict["mailServer"] = mail_server
        if email_settings is not UNSET:
            field_dict["emailSettings"] = email_settings
        if app_client_id is not UNSET:
            field_dict["appClientId"] = app_client_id
        if client_secret is not UNSET:
            field_dict["clientSecret"] = client_secret
        if is_default_app is not UNSET:
            field_dict["isDefaultApp"] = is_default_app

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.general_options_email_settings_model import (
            GeneralOptionsEmailSettingsModel,
        )

        d = dict(src_dict)
        notifications_enabled = d.pop("notificationsEnabled")

        _mail_server = d.pop("mailServer", UNSET)
        mail_server: EEmailSettingsServerType | Unset
        if isinstance(_mail_server, Unset):
            mail_server = UNSET
        else:
            mail_server = EEmailSettingsServerType(_mail_server)

        _email_settings = d.pop("emailSettings", UNSET)
        email_settings: GeneralOptionsEmailSettingsModel | Unset
        if isinstance(_email_settings, Unset):
            email_settings = UNSET
        else:
            email_settings = GeneralOptionsEmailSettingsModel.from_dict(_email_settings)

        app_client_id = d.pop("appClientId", UNSET)

        client_secret = d.pop("clientSecret", UNSET)

        is_default_app = d.pop("isDefaultApp", UNSET)

        general_options_gmail_server_settings_model = cls(
            notifications_enabled=notifications_enabled,
            mail_server=mail_server,
            email_settings=email_settings,
            app_client_id=app_client_id,
            client_secret=client_secret,
            is_default_app=is_default_app,
        )

        general_options_gmail_server_settings_model.additional_properties = d
        return general_options_gmail_server_settings_model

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
