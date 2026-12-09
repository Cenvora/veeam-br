from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resource_tag_definition_model import ResourceTagDefinitionModel
from ...models.resource_tag_definition_spec import ResourceTagDefinitionSpec
from ...types import Response


def _get_kwargs(
    *,
    body: ResourceTagDefinitionSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/resourceTags/definitions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ResourceTagDefinitionModel | None:
    if response.status_code == 200:
        response_200 = ResourceTagDefinitionModel.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ResourceTagDefinitionModel.from_dict(response.json())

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
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ResourceTagDefinitionModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagDefinitionSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagDefinitionModel]:
    r"""Create Tag Definition

     The HTTP POST request to the `/api/v1/resourceTags/definitions` endpoint creates a tag definition
    for the specified key. If a definition with this key already exists, the request returns the
    existing definition and does not change its settings. To change the settings, run the [Edit Tag
    Definition](Resource-Tags#operation/UpdateResourceTagDefinition) request.<p>You can create a
    definition without values to configure its settings before you assign the first value. A definition
    created with this request keeps values that are no longer assigned: when the last assignment of a
    value is removed, the value remains and can be assigned again. A definition created by an assignment
    request with the `createTagDefinition` property set to `true` removes a value when the last
    assignment of the value is removed.</p><div class=\"note\"><strong>NOTE</strong><br>In this version,
    you can create definitions only for system tags, and only on a backup server managed by Veeam
    Service Provider Console.</div><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDefinitionSpec): Tag definition settings. If you create a definition,
            properties that the request does not contain take their default values. If you edit a
            definition, properties that the request does not contain keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagDefinitionModel]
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
    body: ResourceTagDefinitionSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagDefinitionModel | None:
    r"""Create Tag Definition

     The HTTP POST request to the `/api/v1/resourceTags/definitions` endpoint creates a tag definition
    for the specified key. If a definition with this key already exists, the request returns the
    existing definition and does not change its settings. To change the settings, run the [Edit Tag
    Definition](Resource-Tags#operation/UpdateResourceTagDefinition) request.<p>You can create a
    definition without values to configure its settings before you assign the first value. A definition
    created with this request keeps values that are no longer assigned: when the last assignment of a
    value is removed, the value remains and can be assigned again. A definition created by an assignment
    request with the `createTagDefinition` property set to `true` removes a value when the last
    assignment of the value is removed.</p><div class=\"note\"><strong>NOTE</strong><br>In this version,
    you can create definitions only for system tags, and only on a backup server managed by Veeam
    Service Provider Console.</div><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDefinitionSpec): Tag definition settings. If you create a definition,
            properties that the request does not contain take their default values. If you edit a
            definition, properties that the request does not contain keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagDefinitionModel
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagDefinitionSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagDefinitionModel]:
    r"""Create Tag Definition

     The HTTP POST request to the `/api/v1/resourceTags/definitions` endpoint creates a tag definition
    for the specified key. If a definition with this key already exists, the request returns the
    existing definition and does not change its settings. To change the settings, run the [Edit Tag
    Definition](Resource-Tags#operation/UpdateResourceTagDefinition) request.<p>You can create a
    definition without values to configure its settings before you assign the first value. A definition
    created with this request keeps values that are no longer assigned: when the last assignment of a
    value is removed, the value remains and can be assigned again. A definition created by an assignment
    request with the `createTagDefinition` property set to `true` removes a value when the last
    assignment of the value is removed.</p><div class=\"note\"><strong>NOTE</strong><br>In this version,
    you can create definitions only for system tags, and only on a backup server managed by Veeam
    Service Provider Console.</div><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDefinitionSpec): Tag definition settings. If you create a definition,
            properties that the request does not contain take their default values. If you edit a
            definition, properties that the request does not contain keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagDefinitionModel]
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
    body: ResourceTagDefinitionSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagDefinitionModel | None:
    r"""Create Tag Definition

     The HTTP POST request to the `/api/v1/resourceTags/definitions` endpoint creates a tag definition
    for the specified key. If a definition with this key already exists, the request returns the
    existing definition and does not change its settings. To change the settings, run the [Edit Tag
    Definition](Resource-Tags#operation/UpdateResourceTagDefinition) request.<p>You can create a
    definition without values to configure its settings before you assign the first value. A definition
    created with this request keeps values that are no longer assigned: when the last assignment of a
    value is removed, the value remains and can be assigned again. A definition created by an assignment
    request with the `createTagDefinition` property set to `true` removes a value when the last
    assignment of the value is removed.</p><div class=\"note\"><strong>NOTE</strong><br>In this version,
    you can create definitions only for system tags, and only on a backup server managed by Veeam
    Service Provider Console.</div><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagDefinitionSpec): Tag definition settings. If you create a definition,
            properties that the request does not contain take their default values. If you edit a
            definition, properties that the request does not contain keep their current values.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagDefinitionModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
