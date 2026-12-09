from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_resource_tag_assignments_order_column import (
    EResourceTagAssignmentsOrderColumn,
)
from ...models.e_resource_tag_entity_type import EResourceTagEntityType
from ...models.error import Error
from ...models.resource_tag_assignments_result import ResourceTagAssignmentsResult
from ...models.resource_tag_query import ResourceTagQuery
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ResourceTagQuery,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = True,
    entity_type_filter: EResourceTagEntityType | Unset = UNSET,
    entity_name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_order_column: str | Unset = UNSET
    if not isinstance(order_column, Unset):
        json_order_column = order_column.value

    params["orderColumn"] = json_order_column

    params["orderAsc"] = order_asc

    json_entity_type_filter: str | Unset = UNSET
    if not isinstance(entity_type_filter, Unset):
        json_entity_type_filter = entity_type_filter.value

    params["entityTypeFilter"] = json_entity_type_filter

    params["entityNameFilter"] = entity_name_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/resourceTags/assignments",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ResourceTagAssignmentsResult | None:
    if response.status_code == 200:
        response_200 = ResourceTagAssignmentsResult.from_dict(response.json())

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
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ResourceTagAssignmentsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagQuery,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = True,
    entity_type_filter: EResourceTagEntityType | Unset = UNSET,
    entity_name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagAssignmentsResult]:
    """Get Tag Assignments by Query

     The HTTP POST request to the `/api/v1/resourceTags/assignments` endpoint gets all entities that
    match every condition of the tag query specified in the request body. Each matching entity is
    returned once. If the `conditions` array is empty, the response contains no entities. The response
    contains only entities that you can access.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EResourceTagAssignmentsOrderColumn | Unset): Sorts assignments by one of the
            assignment parameters.
        order_asc (bool | Unset):  Default: True.
        entity_type_filter (EResourceTagEntityType | Unset): Type of the tagged entity.
        entity_name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagQuery): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery`
            filter does not filter objects, and the [Get Tag Assignments by Query](Resource-
            Tags#operation/GetResourceTagAssignments) request returns no entities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagAssignmentsResult]
    """

    kwargs = _get_kwargs(
        body=body,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        entity_type_filter=entity_type_filter,
        entity_name_filter=entity_name_filter,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagQuery,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = True,
    entity_type_filter: EResourceTagEntityType | Unset = UNSET,
    entity_name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagAssignmentsResult | None:
    """Get Tag Assignments by Query

     The HTTP POST request to the `/api/v1/resourceTags/assignments` endpoint gets all entities that
    match every condition of the tag query specified in the request body. Each matching entity is
    returned once. If the `conditions` array is empty, the response contains no entities. The response
    contains only entities that you can access.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EResourceTagAssignmentsOrderColumn | Unset): Sorts assignments by one of the
            assignment parameters.
        order_asc (bool | Unset):  Default: True.
        entity_type_filter (EResourceTagEntityType | Unset): Type of the tagged entity.
        entity_name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagQuery): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery`
            filter does not filter objects, and the [Get Tag Assignments by Query](Resource-
            Tags#operation/GetResourceTagAssignments) request returns no entities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagAssignmentsResult
    """

    return sync_detailed(
        client=client,
        body=body,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        entity_type_filter=entity_type_filter,
        entity_name_filter=entity_name_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagQuery,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = True,
    entity_type_filter: EResourceTagEntityType | Unset = UNSET,
    entity_name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagAssignmentsResult]:
    """Get Tag Assignments by Query

     The HTTP POST request to the `/api/v1/resourceTags/assignments` endpoint gets all entities that
    match every condition of the tag query specified in the request body. Each matching entity is
    returned once. If the `conditions` array is empty, the response contains no entities. The response
    contains only entities that you can access.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EResourceTagAssignmentsOrderColumn | Unset): Sorts assignments by one of the
            assignment parameters.
        order_asc (bool | Unset):  Default: True.
        entity_type_filter (EResourceTagEntityType | Unset): Type of the tagged entity.
        entity_name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagQuery): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery`
            filter does not filter objects, and the [Get Tag Assignments by Query](Resource-
            Tags#operation/GetResourceTagAssignments) request returns no entities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagAssignmentsResult]
    """

    kwargs = _get_kwargs(
        body=body,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        entity_type_filter=entity_type_filter,
        entity_name_filter=entity_name_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagQuery,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EResourceTagAssignmentsOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = True,
    entity_type_filter: EResourceTagEntityType | Unset = UNSET,
    entity_name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagAssignmentsResult | None:
    """Get Tag Assignments by Query

     The HTTP POST request to the `/api/v1/resourceTags/assignments` endpoint gets all entities that
    match every condition of the tag query specified in the request body. Each matching entity is
    returned once. If the `conditions` array is empty, the response contains no entities. The response
    contains only entities that you can access.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EResourceTagAssignmentsOrderColumn | Unset): Sorts assignments by one of the
            assignment parameters.
        order_asc (bool | Unset):  Default: True.
        entity_type_filter (EResourceTagEntityType | Unset): Type of the tagged entity.
        entity_name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagQuery): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery`
            filter does not filter objects, and the [Get Tag Assignments by Query](Resource-
            Tags#operation/GetResourceTagAssignments) request returns no entities.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagAssignmentsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            entity_type_filter=entity_type_filter,
            entity_name_filter=entity_name_filter,
            x_api_version=x_api_version,
        )
    ).parsed
