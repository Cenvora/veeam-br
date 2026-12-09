from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.authorization_event_model import AuthorizationEventModel
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/authorization/events/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AuthorizationEventModel | Error | None:
    if response.status_code == 200:
        response_200 = AuthorizationEventModel.from_dict(response.json())

        return response_200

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
) -> Response[AuthorizationEventModel | Error]:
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
    x_api_version: str = "1.3-rev3",
) -> Response[AuthorizationEventModel | Error]:
    """Get Authorization Event

     The HTTP GET request to the `/api/v1/authorization/events/{id}` endpoint gets an authorization event
    that has the specified `id`.<p>**Deprecated**&#58; this endpoint returns both approval events and
    Veeam Software Appliance events. Use the [Get Approval Event](Security#operation/GetApprovalEvent)
    request for approval events and the [Get Software Appliance
    Event](Security#operation/GetSoftwareApplianceEvent) request for Veeam Software Appliance events.
    This endpoint keeps returning both categories.</p> <p>**Available to**&#58; Backup Administrator,
    Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationEventModel | Error]
    """

    kwargs = _get_kwargs(
        id=id,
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
    x_api_version: str = "1.3-rev3",
) -> AuthorizationEventModel | Error | None:
    """Get Authorization Event

     The HTTP GET request to the `/api/v1/authorization/events/{id}` endpoint gets an authorization event
    that has the specified `id`.<p>**Deprecated**&#58; this endpoint returns both approval events and
    Veeam Software Appliance events. Use the [Get Approval Event](Security#operation/GetApprovalEvent)
    request for approval events and the [Get Software Appliance
    Event](Security#operation/GetSoftwareApplianceEvent) request for Veeam Software Appliance events.
    This endpoint keeps returning both categories.</p> <p>**Available to**&#58; Backup Administrator,
    Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationEventModel | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[AuthorizationEventModel | Error]:
    """Get Authorization Event

     The HTTP GET request to the `/api/v1/authorization/events/{id}` endpoint gets an authorization event
    that has the specified `id`.<p>**Deprecated**&#58; this endpoint returns both approval events and
    Veeam Software Appliance events. Use the [Get Approval Event](Security#operation/GetApprovalEvent)
    request for approval events and the [Get Software Appliance
    Event](Security#operation/GetSoftwareApplianceEvent) request for Veeam Software Appliance events.
    This endpoint keeps returning both categories.</p> <p>**Available to**&#58; Backup Administrator,
    Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuthorizationEventModel | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> AuthorizationEventModel | Error | None:
    """Get Authorization Event

     The HTTP GET request to the `/api/v1/authorization/events/{id}` endpoint gets an authorization event
    that has the specified `id`.<p>**Deprecated**&#58; this endpoint returns both approval events and
    Veeam Software Appliance events. Use the [Get Approval Event](Security#operation/GetApprovalEvent)
    request for approval events and the [Get Software Appliance
    Event](Security#operation/GetSoftwareApplianceEvent) request for Veeam Software Appliance events.
    This endpoint keeps returning both categories.</p> <p>**Available to**&#58; Backup Administrator,
    Security Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuthorizationEventModel | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
