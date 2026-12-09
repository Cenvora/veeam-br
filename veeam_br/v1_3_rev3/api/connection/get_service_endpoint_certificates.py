from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.service_endpoint_certificates_model import (
    ServiceEndpointCertificatesModel,
)
from ...models.service_endpoint_certificates_spec import ServiceEndpointCertificatesSpec
from ...types import Response


def _get_kwargs(
    *,
    body: ServiceEndpointCertificatesSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/serviceEndpointCertificates",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ServiceEndpointCertificatesModel | None:
    if response.status_code == 201:
        response_201 = ServiceEndpointCertificatesModel.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ServiceEndpointCertificatesModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ServiceEndpointCertificatesSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ServiceEndpointCertificatesModel]:
    """Request Regional Service Endpoint Certificates

     The HTTP POST request to the `/api/v1/serviceEndpointCertificates` endpoint gets TLS certificates of
    the service endpoints of the specified OpenStack-based server: the Keystone endpoint and the
    regional endpoints. To get the certificate of the Keystone endpoint, first run the [Request TLS
    Certificate or SSH Fingerprint](Connection#operation/GetConnectionCertificate) request. Then pass
    the thumbprint of the certificate in the `certificateThumbprint` property. If the Keystone
    certificate is not trusted and the thumbprint is missing or does not match it, the request fails and
    Veeam Backup & Replication does not send the credentials. The response contains the certificates of
    all endpoints. The `isTrusted` property shows whether a certificate is already trusted. To trust the
    certificates, pass the thumbprints of the untrusted ones and the Keystone thumbprint in the
    `certificateThumbprints` array when you add the server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ServiceEndpointCertificatesSpec): Settings for getting the certificates of the
            regional service endpoints of an OpenStack server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceEndpointCertificatesModel]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ServiceEndpointCertificatesSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ServiceEndpointCertificatesModel | None:
    """Request Regional Service Endpoint Certificates

     The HTTP POST request to the `/api/v1/serviceEndpointCertificates` endpoint gets TLS certificates of
    the service endpoints of the specified OpenStack-based server: the Keystone endpoint and the
    regional endpoints. To get the certificate of the Keystone endpoint, first run the [Request TLS
    Certificate or SSH Fingerprint](Connection#operation/GetConnectionCertificate) request. Then pass
    the thumbprint of the certificate in the `certificateThumbprint` property. If the Keystone
    certificate is not trusted and the thumbprint is missing or does not match it, the request fails and
    Veeam Backup & Replication does not send the credentials. The response contains the certificates of
    all endpoints. The `isTrusted` property shows whether a certificate is already trusted. To trust the
    certificates, pass the thumbprints of the untrusted ones and the Keystone thumbprint in the
    `certificateThumbprints` array when you add the server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ServiceEndpointCertificatesSpec): Settings for getting the certificates of the
            regional service endpoints of an OpenStack server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceEndpointCertificatesModel
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ServiceEndpointCertificatesSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ServiceEndpointCertificatesModel]:
    """Request Regional Service Endpoint Certificates

     The HTTP POST request to the `/api/v1/serviceEndpointCertificates` endpoint gets TLS certificates of
    the service endpoints of the specified OpenStack-based server: the Keystone endpoint and the
    regional endpoints. To get the certificate of the Keystone endpoint, first run the [Request TLS
    Certificate or SSH Fingerprint](Connection#operation/GetConnectionCertificate) request. Then pass
    the thumbprint of the certificate in the `certificateThumbprint` property. If the Keystone
    certificate is not trusted and the thumbprint is missing or does not match it, the request fails and
    Veeam Backup & Replication does not send the credentials. The response contains the certificates of
    all endpoints. The `isTrusted` property shows whether a certificate is already trusted. To trust the
    certificates, pass the thumbprints of the untrusted ones and the Keystone thumbprint in the
    `certificateThumbprints` array when you add the server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ServiceEndpointCertificatesSpec): Settings for getting the certificates of the
            regional service endpoints of an OpenStack server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ServiceEndpointCertificatesModel]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ServiceEndpointCertificatesSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ServiceEndpointCertificatesModel | None:
    """Request Regional Service Endpoint Certificates

     The HTTP POST request to the `/api/v1/serviceEndpointCertificates` endpoint gets TLS certificates of
    the service endpoints of the specified OpenStack-based server: the Keystone endpoint and the
    regional endpoints. To get the certificate of the Keystone endpoint, first run the [Request TLS
    Certificate or SSH Fingerprint](Connection#operation/GetConnectionCertificate) request. Then pass
    the thumbprint of the certificate in the `certificateThumbprint` property. If the Keystone
    certificate is not trusted and the thumbprint is missing or does not match it, the request fails and
    Veeam Backup & Replication does not send the credentials. The response contains the certificates of
    all endpoints. The `isTrusted` property shows whether a certificate is already trusted. To trust the
    certificates, pass the thumbprints of the untrusted ones and the Keystone thumbprint in the
    `certificateThumbprints` array when you add the server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ServiceEndpointCertificatesSpec): Settings for getting the certificates of the
            regional service endpoints of an OpenStack server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ServiceEndpointCertificatesModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
