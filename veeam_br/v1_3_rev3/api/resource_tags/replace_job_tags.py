from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resource_tag_assign_spec import ResourceTagAssignSpec
from ...models.resource_tag_values_result import ResourceTagValuesResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ResourceTagAssignSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["propagateToBackups"] = propagate_to_backups

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/jobs/{id}/resourceTags".format(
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
) -> Error | ResourceTagValuesResult | None:
    if response.status_code == 200:
        response_200 = ResourceTagValuesResult.from_dict(response.json())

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
) -> Response[Error | ResourceTagValuesResult]:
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
    body: ResourceTagAssignSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagValuesResult]:
    """Replace Job Tags

     The HTTP PUT request to the `/api/v1/jobs/{id}/resourceTags` endpoint replaces all tags of the job
    that has the specified `id` with the tags specified in the request. Tags that the request does not
    contain are removed from the job. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values. The response
    contains all tags of the job after the change.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagAssignSpec): Tag assignment settings. For a POST request, the settings
            contain the tags to assign. For a PUT request, the settings contain the complete set of
            tags that replaces the current tags. By default, the tag keys and values must already
            exist.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagValuesResult]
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
    body: ResourceTagAssignSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagValuesResult | None:
    """Replace Job Tags

     The HTTP PUT request to the `/api/v1/jobs/{id}/resourceTags` endpoint replaces all tags of the job
    that has the specified `id` with the tags specified in the request. Tags that the request does not
    contain are removed from the job. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values. The response
    contains all tags of the job after the change.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagAssignSpec): Tag assignment settings. For a POST request, the settings
            contain the tags to assign. For a PUT request, the settings contain the complete set of
            tags that replaces the current tags. By default, the tag keys and values must already
            exist.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagValuesResult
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
    body: ResourceTagAssignSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagValuesResult]:
    """Replace Job Tags

     The HTTP PUT request to the `/api/v1/jobs/{id}/resourceTags` endpoint replaces all tags of the job
    that has the specified `id` with the tags specified in the request. Tags that the request does not
    contain are removed from the job. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values. The response
    contains all tags of the job after the change.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagAssignSpec): Tag assignment settings. For a POST request, the settings
            contain the tags to assign. For a PUT request, the settings contain the complete set of
            tags that replaces the current tags. By default, the tag keys and values must already
            exist.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagValuesResult]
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
    body: ResourceTagAssignSpec,
    propagate_to_backups: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagValuesResult | None:
    """Replace Job Tags

     The HTTP PUT request to the `/api/v1/jobs/{id}/resourceTags` endpoint replaces all tags of the job
    that has the specified `id` with the tags specified in the request. Tags that the request does not
    contain are removed from the job. If a removed value has no assignments left, Veeam Backup &
    Replication deletes the value unless its tag definition keeps unassigned values. The response
    contains all tags of the job after the change.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        propagate_to_backups (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagAssignSpec): Tag assignment settings. For a POST request, the settings
            contain the tags to assign. For a PUT request, the settings contain the complete set of
            tags that replaces the current tags. By default, the tag keys and values must already
            exist.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagValuesResult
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
