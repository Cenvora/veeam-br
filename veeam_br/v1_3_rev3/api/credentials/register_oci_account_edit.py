from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.oci_account_edit_register_spec import OciAccountEditRegisterSpec
from ...models.session_model import SessionModel
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: OciAccountEditRegisterSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudCredentials/oracleCloud/{id}/register".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SessionModel | None:
    if response.status_code == 201:
        response_201 = SessionModel.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SessionModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OciAccountEditRegisterSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Validate New Credentials of Oracle Cloud Infrastructure Account

     The HTTP POST request to the `/api/v1/cloudCredentials/oracleCloud/{id}/register` endpoint starts a
    session that validates new credentials of an Oracle Cloud Infrastructure account that has the
    specified `id`, and keeps them under a registration token. Every field of the request body is
    optional, and an omitted field keeps the stored value. When the session finishes successfully, its
    `resourceId` is the token. To apply the credentials, send the token in a `PUT
    /api/v1/cloudCredentials/{id}` request for the same account before the token expires.<p>**Available
    to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (OciAccountEditRegisterSpec): New credentials of an existing Oracle Cloud
            Infrastructure account to validate before the account is edited. Every field is optional,
            and an omitted field keeps the value stored for the account. A `privateKey` without
            `passphrase` removes the stored passphrase.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OciAccountEditRegisterSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Validate New Credentials of Oracle Cloud Infrastructure Account

     The HTTP POST request to the `/api/v1/cloudCredentials/oracleCloud/{id}/register` endpoint starts a
    session that validates new credentials of an Oracle Cloud Infrastructure account that has the
    specified `id`, and keeps them under a registration token. Every field of the request body is
    optional, and an omitted field keeps the stored value. When the session finishes successfully, its
    `resourceId` is the token. To apply the credentials, send the token in a `PUT
    /api/v1/cloudCredentials/{id}` request for the same account before the token expires.<p>**Available
    to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (OciAccountEditRegisterSpec): New credentials of an existing Oracle Cloud
            Infrastructure account to validate before the account is edited. Every field is optional,
            and an omitted field keeps the value stored for the account. A `privateKey` without
            `passphrase` removes the stored passphrase.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OciAccountEditRegisterSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Validate New Credentials of Oracle Cloud Infrastructure Account

     The HTTP POST request to the `/api/v1/cloudCredentials/oracleCloud/{id}/register` endpoint starts a
    session that validates new credentials of an Oracle Cloud Infrastructure account that has the
    specified `id`, and keeps them under a registration token. Every field of the request body is
    optional, and an omitted field keeps the stored value. When the session finishes successfully, its
    `resourceId` is the token. To apply the credentials, send the token in a `PUT
    /api/v1/cloudCredentials/{id}` request for the same account before the token expires.<p>**Available
    to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (OciAccountEditRegisterSpec): New credentials of an existing Oracle Cloud
            Infrastructure account to validate before the account is edited. Every field is optional,
            and an omitted field keeps the value stored for the account. A `privateKey` without
            `passphrase` removes the stored passphrase.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OciAccountEditRegisterSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Validate New Credentials of Oracle Cloud Infrastructure Account

     The HTTP POST request to the `/api/v1/cloudCredentials/oracleCloud/{id}/register` endpoint starts a
    session that validates new credentials of an Oracle Cloud Infrastructure account that has the
    specified `id`, and keeps them under a registration token. Every field of the request body is
    optional, and an omitted field keeps the stored value. When the session finishes successfully, its
    `resourceId` is the token. To apply the credentials, send the token in a `PUT
    /api/v1/cloudCredentials/{id}` request for the same account before the token expires.<p>**Available
    to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (OciAccountEditRegisterSpec): New credentials of an existing Oracle Cloud
            Infrastructure account to validate before the account is edited. Every field is optional,
            and an omitted field keeps the value stored for the account. A `privateKey` without
            `passphrase` removes the stored passphrase.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
