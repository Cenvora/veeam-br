from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.external_repository_spec import ExternalRepositorySpec
from ...models.session_model import SessionModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ExternalRepositorySpec,
    overwrite_owner: bool | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["overwriteOwner"] = overwrite_owner

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/backupInfrastructure/externalRepositories/{id}".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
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
    body: ExternalRepositorySpec,
    overwrite_owner: bool | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit External Repository

     The HTTP PUT request to the `/api/v1/backupInfrastructure/externalRepositories/{id}` endpoint edits
    an external repository that has the specified `id`. The `type` property must match the type of the
    repository. You cannot change the location of the repository&#58; the `regionId`, `bucketName`,
    `containerName` and `folderName` properties, the `account.regionType` property of Amazon S3
    repositories and the `account.vaultId` property of Veeam Data Cloud Vault
    repositories.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        overwrite_owner (bool | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositorySpec): External repository settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        overwrite_owner=overwrite_owner,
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
    body: ExternalRepositorySpec,
    overwrite_owner: bool | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit External Repository

     The HTTP PUT request to the `/api/v1/backupInfrastructure/externalRepositories/{id}` endpoint edits
    an external repository that has the specified `id`. The `type` property must match the type of the
    repository. You cannot change the location of the repository&#58; the `regionId`, `bucketName`,
    `containerName` and `folderName` properties, the `account.regionType` property of Amazon S3
    repositories and the `account.vaultId` property of Veeam Data Cloud Vault
    repositories.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        overwrite_owner (bool | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositorySpec): External repository settings.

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
        overwrite_owner=overwrite_owner,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositorySpec,
    overwrite_owner: bool | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit External Repository

     The HTTP PUT request to the `/api/v1/backupInfrastructure/externalRepositories/{id}` endpoint edits
    an external repository that has the specified `id`. The `type` property must match the type of the
    repository. You cannot change the location of the repository&#58; the `regionId`, `bucketName`,
    `containerName` and `folderName` properties, the `account.regionType` property of Amazon S3
    repositories and the `account.vaultId` property of Veeam Data Cloud Vault
    repositories.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        overwrite_owner (bool | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositorySpec): External repository settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        overwrite_owner=overwrite_owner,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositorySpec,
    overwrite_owner: bool | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit External Repository

     The HTTP PUT request to the `/api/v1/backupInfrastructure/externalRepositories/{id}` endpoint edits
    an external repository that has the specified `id`. The `type` property must match the type of the
    repository. You cannot change the location of the repository&#58; the `regionId`, `bucketName`,
    `containerName` and `folderName` properties, the `account.regionType` property of Amazon S3
    repositories and the `account.vaultId` property of Veeam Data Cloud Vault
    repositories.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        overwrite_owner (bool | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositorySpec): External repository settings.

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
            overwrite_owner=overwrite_owner,
            x_api_version=x_api_version,
        )
    ).parsed
