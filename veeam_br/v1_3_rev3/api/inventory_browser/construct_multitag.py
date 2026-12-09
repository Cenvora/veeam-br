from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.construct_multitag_spec import ConstructMultitagSpec
from ...models.error import Error
from ...models.vmware_object_model import VmwareObjectModel
from ...types import Response


def _get_kwargs(
    *,
    body: ConstructMultitagSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/vSphere/constructMultitag",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | VmwareObjectModel | None:
    if response.status_code == 200:
        response_200 = VmwareObjectModel.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | VmwareObjectModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConstructMultitagSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | VmwareObjectModel]:
    r"""Construct VMware vSphere Tag Combination (Multitag)

     The HTTP POST request to the `/api/v1/inventory/vSphere/constructMultitag` endpoint constructs a tag
    combination (`Multitag` type) from VMware vSphere tags. A job that includes a tag combination
    processes only the objects that have all of the specified tags. You can add the returned object to a
    job.<div class=\"note\"><strong>NOTE</strong><br>All specified tags must belong to the same VMware
    vSphere server. Veeam Backup & Replication sorts the tags, so the same set of tags always produces
    the same object. The request does not create any object in the VMware vSphere hierarchy. It only
    constructs the inventory object that you can add to a job.</div><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ConstructMultitagSpec): Settings for a VMware vSphere tag combination.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VmwareObjectModel]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ConstructMultitagSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | VmwareObjectModel | None:
    r"""Construct VMware vSphere Tag Combination (Multitag)

     The HTTP POST request to the `/api/v1/inventory/vSphere/constructMultitag` endpoint constructs a tag
    combination (`Multitag` type) from VMware vSphere tags. A job that includes a tag combination
    processes only the objects that have all of the specified tags. You can add the returned object to a
    job.<div class=\"note\"><strong>NOTE</strong><br>All specified tags must belong to the same VMware
    vSphere server. Veeam Backup & Replication sorts the tags, so the same set of tags always produces
    the same object. The request does not create any object in the VMware vSphere hierarchy. It only
    constructs the inventory object that you can add to a job.</div><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ConstructMultitagSpec): Settings for a VMware vSphere tag combination.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VmwareObjectModel
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConstructMultitagSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | VmwareObjectModel]:
    r"""Construct VMware vSphere Tag Combination (Multitag)

     The HTTP POST request to the `/api/v1/inventory/vSphere/constructMultitag` endpoint constructs a tag
    combination (`Multitag` type) from VMware vSphere tags. A job that includes a tag combination
    processes only the objects that have all of the specified tags. You can add the returned object to a
    job.<div class=\"note\"><strong>NOTE</strong><br>All specified tags must belong to the same VMware
    vSphere server. Veeam Backup & Replication sorts the tags, so the same set of tags always produces
    the same object. The request does not create any object in the VMware vSphere hierarchy. It only
    constructs the inventory object that you can add to a job.</div><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ConstructMultitagSpec): Settings for a VMware vSphere tag combination.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VmwareObjectModel]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ConstructMultitagSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | VmwareObjectModel | None:
    r"""Construct VMware vSphere Tag Combination (Multitag)

     The HTTP POST request to the `/api/v1/inventory/vSphere/constructMultitag` endpoint constructs a tag
    combination (`Multitag` type) from VMware vSphere tags. A job that includes a tag combination
    processes only the objects that have all of the specified tags. You can add the returned object to a
    job.<div class=\"note\"><strong>NOTE</strong><br>All specified tags must belong to the same VMware
    vSphere server. Veeam Backup & Replication sorts the tags, so the same set of tags always produces
    the same object. The request does not create any object in the VMware vSphere hierarchy. It only
    constructs the inventory object that you can add to a job.</div><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ConstructMultitagSpec): Settings for a VMware vSphere tag combination.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VmwareObjectModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
