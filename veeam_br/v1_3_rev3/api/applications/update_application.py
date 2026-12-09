from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_model import ApplicationModel
from ...models.application_update_spec import ApplicationUpdateSpec
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: ApplicationUpdateSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/security/applications/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplicationModel | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationModel.from_dict(response.json())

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
) -> Response[ApplicationModel | Error]:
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
    body: ApplicationUpdateSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationModel | Error]:
    """Edit Application

     The HTTP PUT request to the `/api/v1/security/applications/{id}` endpoint edits the name and
    description of the application that has the specified `id`. The request does not change the client
    ID, client secret or roles of the application. To change the roles, run the [Edit Roles Assigned to
    Application](Applications#operation/UpdateApplicationRoles) request.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationUpdateSpec): Application settings. Veeam Backup & Replication changes
            only the properties that the request contains. Properties that are omitted or set to
            `null` keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationModel | Error]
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
    body: ApplicationUpdateSpec,
    x_api_version: str = "1.3-rev3",
) -> ApplicationModel | Error | None:
    """Edit Application

     The HTTP PUT request to the `/api/v1/security/applications/{id}` endpoint edits the name and
    description of the application that has the specified `id`. The request does not change the client
    ID, client secret or roles of the application. To change the roles, run the [Edit Roles Assigned to
    Application](Applications#operation/UpdateApplicationRoles) request.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationUpdateSpec): Application settings. Veeam Backup & Replication changes
            only the properties that the request contains. Properties that are omitted or set to
            `null` keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationModel | Error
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
    body: ApplicationUpdateSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationModel | Error]:
    """Edit Application

     The HTTP PUT request to the `/api/v1/security/applications/{id}` endpoint edits the name and
    description of the application that has the specified `id`. The request does not change the client
    ID, client secret or roles of the application. To change the roles, run the [Edit Roles Assigned to
    Application](Applications#operation/UpdateApplicationRoles) request.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationUpdateSpec): Application settings. Veeam Backup & Replication changes
            only the properties that the request contains. Properties that are omitted or set to
            `null` keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationModel | Error]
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
    body: ApplicationUpdateSpec,
    x_api_version: str = "1.3-rev3",
) -> ApplicationModel | Error | None:
    """Edit Application

     The HTTP PUT request to the `/api/v1/security/applications/{id}` endpoint edits the name and
    description of the application that has the specified `id`. The request does not change the client
    ID, client secret or roles of the application. To change the roles, run the [Edit Roles Assigned to
    Application](Applications#operation/UpdateApplicationRoles) request.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationUpdateSpec): Application settings. Veeam Backup & Replication changes
            only the properties that the request contains. Properties that are omitted or set to
            `null` keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationModel | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
