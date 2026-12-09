from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_forest_certificate_spec import (
    ActiveDirectoryForestCertificateSpec,
)
from ...models.connection_certificate_model import ConnectionCertificateModel
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: ActiveDirectoryForestCertificateSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/activeDirectory/forestCertificate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConnectionCertificateModel | Error | None:
    if response.status_code == 200:
        response_200 = ConnectionCertificateModel.from_dict(response.json())

        return response_200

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
) -> Response[ConnectionCertificateModel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestCertificateSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ConnectionCertificateModel | Error]:
    """Get Microsoft Active Directory Domain Controller Certificate

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forestCertificate` endpoint gets the
    TLS certificate that a domain controller presents for LDAPS connections. The `isTrusted` property of
    the response shows whether the backup server already trusts the certificate.<p>Run this request
    before you discover a forest whose certificate is not trusted yet. Show the certificate to the user,
    and specify its `thumbprint` in the `certificateThumbprint` property of the [Discover Microsoft
    Active Directory Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request. When
    you discover the forest, Veeam Backup & Replication saves the certificate authorities of the forest,
    so the next discoveries and rescans do not require the thumbprint.</p><p>**Available to**&#58;
    Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestCertificateSpec): Settings for getting the TLS certificate of a
            domain controller.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionCertificateModel | Error]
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
    body: ActiveDirectoryForestCertificateSpec,
    x_api_version: str = "1.3-rev3",
) -> ConnectionCertificateModel | Error | None:
    """Get Microsoft Active Directory Domain Controller Certificate

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forestCertificate` endpoint gets the
    TLS certificate that a domain controller presents for LDAPS connections. The `isTrusted` property of
    the response shows whether the backup server already trusts the certificate.<p>Run this request
    before you discover a forest whose certificate is not trusted yet. Show the certificate to the user,
    and specify its `thumbprint` in the `certificateThumbprint` property of the [Discover Microsoft
    Active Directory Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request. When
    you discover the forest, Veeam Backup & Replication saves the certificate authorities of the forest,
    so the next discoveries and rescans do not require the thumbprint.</p><p>**Available to**&#58;
    Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestCertificateSpec): Settings for getting the TLS certificate of a
            domain controller.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionCertificateModel | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestCertificateSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ConnectionCertificateModel | Error]:
    """Get Microsoft Active Directory Domain Controller Certificate

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forestCertificate` endpoint gets the
    TLS certificate that a domain controller presents for LDAPS connections. The `isTrusted` property of
    the response shows whether the backup server already trusts the certificate.<p>Run this request
    before you discover a forest whose certificate is not trusted yet. Show the certificate to the user,
    and specify its `thumbprint` in the `certificateThumbprint` property of the [Discover Microsoft
    Active Directory Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request. When
    you discover the forest, Veeam Backup & Replication saves the certificate authorities of the forest,
    so the next discoveries and rescans do not require the thumbprint.</p><p>**Available to**&#58;
    Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestCertificateSpec): Settings for getting the TLS certificate of a
            domain controller.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionCertificateModel | Error]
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
    body: ActiveDirectoryForestCertificateSpec,
    x_api_version: str = "1.3-rev3",
) -> ConnectionCertificateModel | Error | None:
    """Get Microsoft Active Directory Domain Controller Certificate

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forestCertificate` endpoint gets the
    TLS certificate that a domain controller presents for LDAPS connections. The `isTrusted` property of
    the response shows whether the backup server already trusts the certificate.<p>Run this request
    before you discover a forest whose certificate is not trusted yet. Show the certificate to the user,
    and specify its `thumbprint` in the `certificateThumbprint` property of the [Discover Microsoft
    Active Directory Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request. When
    you discover the forest, Veeam Backup & Replication saves the certificate authorities of the forest,
    so the next discoveries and rescans do not require the thumbprint.</p><p>**Available to**&#58;
    Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestCertificateSpec): Settings for getting the TLS certificate of a
            domain controller.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionCertificateModel | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
