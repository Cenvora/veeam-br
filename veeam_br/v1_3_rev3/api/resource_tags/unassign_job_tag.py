from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resource_tag_deletion_spec import ResourceTagDeletionSpec
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ResourceTagDeletionSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["propagateToBackups"] = propagate_to_backups

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/jobs/{id}/resourceTags/unassign".format(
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
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error]:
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
    body: ResourceTagDeletionSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[Any | Error]:
    """Remove Job Tags

     The HTTP POST request to the `/api/v1/jobs/{id}/resourceTags/unassign` endpoint removes tags from
    the job that has the specified `id`. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDeletionSpec): Settings for removing tags from an entity. If any of the
            specified tags does not exist or is not assigned to the entity, the request returns the
            404 error, and no tags are removed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        propagate_to_backups=propagate_to_backups,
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
    body: ResourceTagDeletionSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Any | Error | None:
    """Remove Job Tags

     The HTTP POST request to the `/api/v1/jobs/{id}/resourceTags/unassign` endpoint removes tags from
    the job that has the specified `id`. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDeletionSpec): Settings for removing tags from an entity. If any of the
            specified tags does not exist or is not assigned to the entity, the request returns the
            404 error, and no tags are removed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        propagate_to_backups=propagate_to_backups,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagDeletionSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[Any | Error]:
    """Remove Job Tags

     The HTTP POST request to the `/api/v1/jobs/{id}/resourceTags/unassign` endpoint removes tags from
    the job that has the specified `id`. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDeletionSpec): Settings for removing tags from an entity. If any of the
            specified tags does not exist or is not assigned to the entity, the request returns the
            404 error, and no tags are removed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        propagate_to_backups=propagate_to_backups,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagDeletionSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Any | Error | None:
    """Remove Job Tags

     The HTTP POST request to the `/api/v1/jobs/{id}/resourceTags/unassign` endpoint removes tags from
    the job that has the specified `id`. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDeletionSpec): Settings for removing tags from an entity. If any of the
            specified tags does not exist or is not assigned to the entity, the request returns the
            404 error, and no tags are removed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            propagate_to_backups=propagate_to_backups,
            x_api_version=x_api_version,
        )
    ).parsed
