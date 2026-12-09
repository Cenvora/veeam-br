from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_forest_model import ActiveDirectoryForestModel
from ...models.error import Error
from ...models.session_model import SessionModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: ActiveDirectoryForestModel,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["performRescan"] = perform_rescan

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/inventory/activeDirectory/forests/{id}".format(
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
    body: ActiveDirectoryForestModel,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit Microsoft Active Directory Forest

     The HTTP PUT request to the `/api/v1/inventory/activeDirectory/forests/{id}` endpoint edits an
    Active Directory forest that has the specified `id`.<p>In the request body, specify the forest
    returned by the [Get Microsoft Active Directory Forest](Inventory-
    Browser#operation/GetActiveDirectoryForest) request with the settings that you want to change. Veeam
    Backup & Replication ignores read-only properties. You cannot change the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`). To change domain controller mappings, use
    `domains[].domainControllers[]`. You cannot add or remove domain controllers. The request does not
    connect to Active Directory.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestModel): Active Directory forest settings.<p>The
            `rootDomainFqdn`, `rootDomainAdId`, `credentialsId`, `slaMonitoring`, `slaRequirements`
            and `schedule` properties have the same format as in the [Add Microsoft Active Directory
            Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request. The model is
            also the request body of the [Edit Microsoft Active Directory Forest](Inventory-
            Browser#operation/EditActiveDirectoryForest) request, so you can change the forest
            returned by the [Get Microsoft Active Directory Forest](Inventory-
            Browser#operation/GetActiveDirectoryForest) request and send it back.</p><p>When you edit
            the forest, consider the following&#58;<ul> <li>`id` must match the forest ID in the path,
            and `rootDomainFqdn` and `rootDomainAdId` must match the forest. You cannot change the
            forest identity.</li> <li>Veeam Backup & Replication ignores the read-only properties
            `lastRescanTime`, `lastSessionId`, `lastSessionTime`, `connectionStatus`,
            `lastConnectionCheckTime`, `nextRescanTime`, `catchAllJobs.jobs[].jobName` and all
            properties under `domains`, except `dcObjectGuid`, `mapping` and `machine` of each domain
            controller.</li> <li>`catchAllJobs`, `slaMonitoring`, `slaRequirements` and `schedule` are
            optional. If you omit one of these properties, the forest keeps its current
            settings.</li></ul></p>

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        perform_rescan=perform_rescan,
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
    body: ActiveDirectoryForestModel,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit Microsoft Active Directory Forest

     The HTTP PUT request to the `/api/v1/inventory/activeDirectory/forests/{id}` endpoint edits an
    Active Directory forest that has the specified `id`.<p>In the request body, specify the forest
    returned by the [Get Microsoft Active Directory Forest](Inventory-
    Browser#operation/GetActiveDirectoryForest) request with the settings that you want to change. Veeam
    Backup & Replication ignores read-only properties. You cannot change the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`). To change domain controller mappings, use
    `domains[].domainControllers[]`. You cannot add or remove domain controllers. The request does not
    connect to Active Directory.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestModel): Active Directory forest settings.<p>The
            `rootDomainFqdn`, `rootDomainAdId`, `credentialsId`, `slaMonitoring`, `slaRequirements`
            and `schedule` properties have the same format as in the [Add Microsoft Active Directory
            Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request. The model is
            also the request body of the [Edit Microsoft Active Directory Forest](Inventory-
            Browser#operation/EditActiveDirectoryForest) request, so you can change the forest
            returned by the [Get Microsoft Active Directory Forest](Inventory-
            Browser#operation/GetActiveDirectoryForest) request and send it back.</p><p>When you edit
            the forest, consider the following&#58;<ul> <li>`id` must match the forest ID in the path,
            and `rootDomainFqdn` and `rootDomainAdId` must match the forest. You cannot change the
            forest identity.</li> <li>Veeam Backup & Replication ignores the read-only properties
            `lastRescanTime`, `lastSessionId`, `lastSessionTime`, `connectionStatus`,
            `lastConnectionCheckTime`, `nextRescanTime`, `catchAllJobs.jobs[].jobName` and all
            properties under `domains`, except `dcObjectGuid`, `mapping` and `machine` of each domain
            controller.</li> <li>`catchAllJobs`, `slaMonitoring`, `slaRequirements` and `schedule` are
            optional. If you omit one of these properties, the forest keeps its current
            settings.</li></ul></p>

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
        perform_rescan=perform_rescan,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestModel,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Edit Microsoft Active Directory Forest

     The HTTP PUT request to the `/api/v1/inventory/activeDirectory/forests/{id}` endpoint edits an
    Active Directory forest that has the specified `id`.<p>In the request body, specify the forest
    returned by the [Get Microsoft Active Directory Forest](Inventory-
    Browser#operation/GetActiveDirectoryForest) request with the settings that you want to change. Veeam
    Backup & Replication ignores read-only properties. You cannot change the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`). To change domain controller mappings, use
    `domains[].domainControllers[]`. You cannot add or remove domain controllers. The request does not
    connect to Active Directory.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestModel): Active Directory forest settings.<p>The
            `rootDomainFqdn`, `rootDomainAdId`, `credentialsId`, `slaMonitoring`, `slaRequirements`
            and `schedule` properties have the same format as in the [Add Microsoft Active Directory
            Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request. The model is
            also the request body of the [Edit Microsoft Active Directory Forest](Inventory-
            Browser#operation/EditActiveDirectoryForest) request, so you can change the forest
            returned by the [Get Microsoft Active Directory Forest](Inventory-
            Browser#operation/GetActiveDirectoryForest) request and send it back.</p><p>When you edit
            the forest, consider the following&#58;<ul> <li>`id` must match the forest ID in the path,
            and `rootDomainFqdn` and `rootDomainAdId` must match the forest. You cannot change the
            forest identity.</li> <li>Veeam Backup & Replication ignores the read-only properties
            `lastRescanTime`, `lastSessionId`, `lastSessionTime`, `connectionStatus`,
            `lastConnectionCheckTime`, `nextRescanTime`, `catchAllJobs.jobs[].jobName` and all
            properties under `domains`, except `dcObjectGuid`, `mapping` and `machine` of each domain
            controller.</li> <li>`catchAllJobs`, `slaMonitoring`, `slaRequirements` and `schedule` are
            optional. If you omit one of these properties, the forest keeps its current
            settings.</li></ul></p>

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        perform_rescan=perform_rescan,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestModel,
    perform_rescan: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Edit Microsoft Active Directory Forest

     The HTTP PUT request to the `/api/v1/inventory/activeDirectory/forests/{id}` endpoint edits an
    Active Directory forest that has the specified `id`.<p>In the request body, specify the forest
    returned by the [Get Microsoft Active Directory Forest](Inventory-
    Browser#operation/GetActiveDirectoryForest) request with the settings that you want to change. Veeam
    Backup & Replication ignores read-only properties. You cannot change the forest identity
    (`rootDomainFqdn` and `rootDomainAdId`). To change domain controller mappings, use
    `domains[].domainControllers[]`. You cannot add or remove domain controllers. The request does not
    connect to Active Directory.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        perform_rescan (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestModel): Active Directory forest settings.<p>The
            `rootDomainFqdn`, `rootDomainAdId`, `credentialsId`, `slaMonitoring`, `slaRequirements`
            and `schedule` properties have the same format as in the [Add Microsoft Active Directory
            Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request. The model is
            also the request body of the [Edit Microsoft Active Directory Forest](Inventory-
            Browser#operation/EditActiveDirectoryForest) request, so you can change the forest
            returned by the [Get Microsoft Active Directory Forest](Inventory-
            Browser#operation/GetActiveDirectoryForest) request and send it back.</p><p>When you edit
            the forest, consider the following&#58;<ul> <li>`id` must match the forest ID in the path,
            and `rootDomainFqdn` and `rootDomainAdId` must match the forest. You cannot change the
            forest identity.</li> <li>Veeam Backup & Replication ignores the read-only properties
            `lastRescanTime`, `lastSessionId`, `lastSessionTime`, `connectionStatus`,
            `lastConnectionCheckTime`, `nextRescanTime`, `catchAllJobs.jobs[].jobName` and all
            properties under `domains`, except `dcObjectGuid`, `mapping` and `machine` of each domain
            controller.</li> <li>`catchAllJobs`, `slaMonitoring`, `slaRequirements` and `schedule` are
            optional. If you omit one of these properties, the forest keeps its current
            settings.</li></ul></p>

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
            perform_rescan=perform_rescan,
            x_api_version=x_api_version,
        )
    ).parsed
