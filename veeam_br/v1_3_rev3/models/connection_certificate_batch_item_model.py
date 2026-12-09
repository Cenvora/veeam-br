from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_managed_server_type import EManagedServerType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_certificate_model import ConnectionCertificateModel


T = TypeVar("T", bound="ConnectionCertificateBatchItemModel")


@_attrs_define
class ConnectionCertificateBatchItemModel:
    """Result of a TLS certificate or SSH fingerprint request for a single host of the batch.

    Attributes:
        server_name (str): Full DNS name or IP address of the server, as submitted in the request.
        type_ (EManagedServerType): Type of the server.
        success (bool): If `true`, the certificate or fingerprint of this host was obtained successfully.
        port (int | Unset): Port used to communicate with the server, as submitted in the request.
        connection_certificate (ConnectionCertificateModel | Unset): Connection fingerprint or certificate.
        error_message (str | Unset): Error message. The response contains the property only if `success` is `false`.
    """

    server_name: str
    type_: EManagedServerType
    success: bool
    port: int | Unset = UNSET
    connection_certificate: ConnectionCertificateModel | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_name = self.server_name

        type_ = self.type_.value

        success = self.success

        port = self.port

        connection_certificate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection_certificate, Unset):
            connection_certificate = self.connection_certificate.to_dict()

        error_message = self.error_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "serverName": server_name,
                "type": type_,
                "success": success,
            }
        )
        if port is not UNSET:
            field_dict["port"] = port
        if connection_certificate is not UNSET:
            field_dict["connectionCertificate"] = connection_certificate
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_certificate_model import ConnectionCertificateModel

        d = dict(src_dict)
        server_name = d.pop("serverName")

        type_ = EManagedServerType(d.pop("type"))

        success = d.pop("success")

        port = d.pop("port", UNSET)

        _connection_certificate = d.pop("connectionCertificate", UNSET)
        connection_certificate: ConnectionCertificateModel | Unset
        if isinstance(_connection_certificate, Unset):
            connection_certificate = UNSET
        else:
            connection_certificate = ConnectionCertificateModel.from_dict(
                _connection_certificate
            )

        error_message = d.pop("errorMessage", UNSET)

        connection_certificate_batch_item_model = cls(
            server_name=server_name,
            type_=type_,
            success=success,
            port=port,
            connection_certificate=connection_certificate,
            error_message=error_message,
        )

        connection_certificate_batch_item_model.additional_properties = d
        return connection_certificate_batch_item_model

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
