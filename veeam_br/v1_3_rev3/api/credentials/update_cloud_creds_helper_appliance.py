from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cloud_helper_appliance_spec import CloudHelperApplianceSpec
from ...models.error import Error
from ...models.session_model import SessionModel
from ...types import Response


def _get_kwargs(
    id: UUID,
    appliance_id: UUID,
    *,
    body: CloudHelperApplianceSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/cloudCredentials/{id}/helperAppliances/{appliance_id}".format(
            id=quote(str(id), safe=""),
            appliance_id=quote(str(appliance_id), safe=""),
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
    appliance_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CloudHelperApplianceSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit Helper Appliance

     The HTTP PUT request to the `/api/v1/cloudCredentials/{id}/helperAppliances/{applianceId}` endpoint
    edits settings of a Linux-based helper appliance that has the specified `applianceId` and is
    configured for the Microsoft Azure compute account with the specified `id`.<p>Veeam Backup &
    Replication redeploys the helper appliance&#58; removes the existing Microsoft Azure VM and creates
    a new VM with the specified settings. The helper appliance keeps its ID, and `resourceReference` of
    the returned session contains this ID.</p><p>Consider the following&#58;<ul> <li>While the session
    is running, the helper appliance is removed and created again. If you run the [Get
    Session](Sessions#operation/GetSession) request during this interval, the response contains
    `resourceId` and `resourceReference` set to `null`.</li> <li>If the session fails, the helper
    appliance is removed and is not created again, and `resourceReference` of the session remains
    `null`. If the account has no other helper appliances, `linuxSupport.isEnabled` of the account
    becomes `false`.</li> <li>The [Get Session](Sessions#operation/GetSession) request for the created
    session is available to the Backup Administrator and Security Administrator roles
    only.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        appliance_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudHelperApplianceSpec): Helper appliance settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        appliance_id=appliance_id,
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    appliance_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CloudHelperApplianceSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit Helper Appliance

     The HTTP PUT request to the `/api/v1/cloudCredentials/{id}/helperAppliances/{applianceId}` endpoint
    edits settings of a Linux-based helper appliance that has the specified `applianceId` and is
    configured for the Microsoft Azure compute account with the specified `id`.<p>Veeam Backup &
    Replication redeploys the helper appliance&#58; removes the existing Microsoft Azure VM and creates
    a new VM with the specified settings. The helper appliance keeps its ID, and `resourceReference` of
    the returned session contains this ID.</p><p>Consider the following&#58;<ul> <li>While the session
    is running, the helper appliance is removed and created again. If you run the [Get
    Session](Sessions#operation/GetSession) request during this interval, the response contains
    `resourceId` and `resourceReference` set to `null`.</li> <li>If the session fails, the helper
    appliance is removed and is not created again, and `resourceReference` of the session remains
    `null`. If the account has no other helper appliances, `linuxSupport.isEnabled` of the account
    becomes `false`.</li> <li>The [Get Session](Sessions#operation/GetSession) request for the created
    session is available to the Backup Administrator and Security Administrator roles
    only.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        appliance_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudHelperApplianceSpec): Helper appliance settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return sync_detailed(
        id=id,
        appliance_id=appliance_id,
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    appliance_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CloudHelperApplianceSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit Helper Appliance

     The HTTP PUT request to the `/api/v1/cloudCredentials/{id}/helperAppliances/{applianceId}` endpoint
    edits settings of a Linux-based helper appliance that has the specified `applianceId` and is
    configured for the Microsoft Azure compute account with the specified `id`.<p>Veeam Backup &
    Replication redeploys the helper appliance&#58; removes the existing Microsoft Azure VM and creates
    a new VM with the specified settings. The helper appliance keeps its ID, and `resourceReference` of
    the returned session contains this ID.</p><p>Consider the following&#58;<ul> <li>While the session
    is running, the helper appliance is removed and created again. If you run the [Get
    Session](Sessions#operation/GetSession) request during this interval, the response contains
    `resourceId` and `resourceReference` set to `null`.</li> <li>If the session fails, the helper
    appliance is removed and is not created again, and `resourceReference` of the session remains
    `null`. If the account has no other helper appliances, `linuxSupport.isEnabled` of the account
    becomes `false`.</li> <li>The [Get Session](Sessions#operation/GetSession) request for the created
    session is available to the Backup Administrator and Security Administrator roles
    only.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        appliance_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudHelperApplianceSpec): Helper appliance settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        appliance_id=appliance_id,
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    appliance_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: CloudHelperApplianceSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit Helper Appliance

     The HTTP PUT request to the `/api/v1/cloudCredentials/{id}/helperAppliances/{applianceId}` endpoint
    edits settings of a Linux-based helper appliance that has the specified `applianceId` and is
    configured for the Microsoft Azure compute account with the specified `id`.<p>Veeam Backup &
    Replication redeploys the helper appliance&#58; removes the existing Microsoft Azure VM and creates
    a new VM with the specified settings. The helper appliance keeps its ID, and `resourceReference` of
    the returned session contains this ID.</p><p>Consider the following&#58;<ul> <li>While the session
    is running, the helper appliance is removed and created again. If you run the [Get
    Session](Sessions#operation/GetSession) request during this interval, the response contains
    `resourceId` and `resourceReference` set to `null`.</li> <li>If the session fails, the helper
    appliance is removed and is not created again, and `resourceReference` of the session remains
    `null`. If the account has no other helper appliances, `linuxSupport.isEnabled` of the account
    becomes `false`.</li> <li>The [Get Session](Sessions#operation/GetSession) request for the created
    session is available to the Backup Administrator and Security Administrator roles
    only.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        id (UUID):
        appliance_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudHelperApplianceSpec): Helper appliance settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            id=id,
            appliance_id=appliance_id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
