from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_forest_spec import ActiveDirectoryForestSpec
from ...models.error import Error
from ...models.session_model import SessionModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ActiveDirectoryForestSpec,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["performRescan"] = perform_rescan

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/activeDirectory/forests",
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
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestSpec,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Add Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forests` endpoint adds an Active
    Directory forest to the inventory.<p>In the request body, specify the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`) returned by the [Discover Microsoft Active Directory
    Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request, the ID of the standard
    credentials record used to connect to the forest, and the domain controllers that you want to add.
    The request does not connect to Active Directory.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestSpec): Settings for an Active Directory forest. The [Add
            Microsoft Active Directory Forest](Inventory-
            Browser#operation/CreateActiveDirectoryForest) request does not connect to Active
            Directory, so specify `rootDomainFqdn` and `rootDomainAdId` returned by forest discovery.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        body=body,
        perform_rescan=perform_rescan,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestSpec,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Add Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forests` endpoint adds an Active
    Directory forest to the inventory.<p>In the request body, specify the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`) returned by the [Discover Microsoft Active Directory
    Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request, the ID of the standard
    credentials record used to connect to the forest, and the domain controllers that you want to add.
    The request does not connect to Active Directory.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestSpec): Settings for an Active Directory forest. The [Add
            Microsoft Active Directory Forest](Inventory-
            Browser#operation/CreateActiveDirectoryForest) request does not connect to Active
            Directory, so specify `rootDomainFqdn` and `rootDomainAdId` returned by forest discovery.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return sync_detailed(
        client=client,
        body=body,
        perform_rescan=perform_rescan,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestSpec,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Add Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forests` endpoint adds an Active
    Directory forest to the inventory.<p>In the request body, specify the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`) returned by the [Discover Microsoft Active Directory
    Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request, the ID of the standard
    credentials record used to connect to the forest, and the domain controllers that you want to add.
    The request does not connect to Active Directory.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestSpec): Settings for an Active Directory forest. The [Add
            Microsoft Active Directory Forest](Inventory-
            Browser#operation/CreateActiveDirectoryForest) request does not connect to Active
            Directory, so specify `rootDomainFqdn` and `rootDomainAdId` returned by forest discovery.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        body=body,
        perform_rescan=perform_rescan,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestSpec,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Add Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/forests` endpoint adds an Active
    Directory forest to the inventory.<p>In the request body, specify the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`) returned by the [Discover Microsoft Active Directory
    Forest](Inventory-Browser#operation/DiscoverActiveDirectoryForest) request, the ID of the standard
    credentials record used to connect to the forest, and the domain controllers that you want to add.
    The request does not connect to Active Directory.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestSpec): Settings for an Active Directory forest. The [Add
            Microsoft Active Directory Forest](Inventory-
            Browser#operation/CreateActiveDirectoryForest) request does not connect to Active
            Directory, so specify `rootDomainFqdn` and `rootDomainAdId` returned by forest discovery.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            perform_rescan=perform_rescan,
            x_api_version=x_api_version,
        )
    ).parsed
