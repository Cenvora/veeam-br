from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.move_backup_spec import MoveBackupSpec
from ...models.session_model import SessionModel
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: MoveBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/backups/{id}/moveTo".format(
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
    body: MoveBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Move Backup to Another Repository

     The HTTP POST request to the `/api/v1/backups/{id}/moveTo` endpoint moves a backup with the
    specified `id` to a specified target repository.<p>To re-compress the moved backup, specify
    `compressionLevel`. If it is omitted or set to `Auto`, the source compression is preserved. A
    compression level cannot be applied if any restore point of the source backup is encrypted.</p><p>To
    encrypt the moved backup, specify `encryption`. You can add encryption but not remove it. An already
    encrypted source keeps its own data encryption, and its encryption keys are re-wrapped under the
    specified password. If the target is a Veeam Data Cloud Vault repository, the moved backup must be
    encrypted. For standalone agent backups moved to a repository that has encryption enabled in its
    access permissions, the encryption key is derived from the repository, so `encryption` must be
    omitted.</p><p>**Available to**&#58; Backup Administrator. Also available to custom roles that have
    backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (MoveBackupSpec): Settings for moving a backup to another repository.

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
    body: MoveBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Move Backup to Another Repository

     The HTTP POST request to the `/api/v1/backups/{id}/moveTo` endpoint moves a backup with the
    specified `id` to a specified target repository.<p>To re-compress the moved backup, specify
    `compressionLevel`. If it is omitted or set to `Auto`, the source compression is preserved. A
    compression level cannot be applied if any restore point of the source backup is encrypted.</p><p>To
    encrypt the moved backup, specify `encryption`. You can add encryption but not remove it. An already
    encrypted source keeps its own data encryption, and its encryption keys are re-wrapped under the
    specified password. If the target is a Veeam Data Cloud Vault repository, the moved backup must be
    encrypted. For standalone agent backups moved to a repository that has encryption enabled in its
    access permissions, the encryption key is derived from the repository, so `encryption` must be
    omitted.</p><p>**Available to**&#58; Backup Administrator. Also available to custom roles that have
    backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (MoveBackupSpec): Settings for moving a backup to another repository.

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
    body: MoveBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Move Backup to Another Repository

     The HTTP POST request to the `/api/v1/backups/{id}/moveTo` endpoint moves a backup with the
    specified `id` to a specified target repository.<p>To re-compress the moved backup, specify
    `compressionLevel`. If it is omitted or set to `Auto`, the source compression is preserved. A
    compression level cannot be applied if any restore point of the source backup is encrypted.</p><p>To
    encrypt the moved backup, specify `encryption`. You can add encryption but not remove it. An already
    encrypted source keeps its own data encryption, and its encryption keys are re-wrapped under the
    specified password. If the target is a Veeam Data Cloud Vault repository, the moved backup must be
    encrypted. For standalone agent backups moved to a repository that has encryption enabled in its
    access permissions, the encryption key is derived from the repository, so `encryption` must be
    omitted.</p><p>**Available to**&#58; Backup Administrator. Also available to custom roles that have
    backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (MoveBackupSpec): Settings for moving a backup to another repository.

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
    body: MoveBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Move Backup to Another Repository

     The HTTP POST request to the `/api/v1/backups/{id}/moveTo` endpoint moves a backup with the
    specified `id` to a specified target repository.<p>To re-compress the moved backup, specify
    `compressionLevel`. If it is omitted or set to `Auto`, the source compression is preserved. A
    compression level cannot be applied if any restore point of the source backup is encrypted.</p><p>To
    encrypt the moved backup, specify `encryption`. You can add encryption but not remove it. An already
    encrypted source keeps its own data encryption, and its encryption keys are re-wrapped under the
    specified password. If the target is a Veeam Data Cloud Vault repository, the moved backup must be
    encrypted. For standalone agent backups moved to a repository that has encryption enabled in its
    access permissions, the encryption key is derived from the repository, so `encryption` must be
    omitted.</p><p>**Available to**&#58; Backup Administrator. Also available to custom roles that have
    backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (MoveBackupSpec): Settings for moving a backup to another repository.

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
