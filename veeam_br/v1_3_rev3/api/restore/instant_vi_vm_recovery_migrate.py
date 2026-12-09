from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.session_model import SessionModel
from ...models.vi_vm_quick_migration_spec import ViVMQuickMigrationSpec
from ...types import Response


def _get_kwargs(
    mount_id: UUID,
    *,
    body: ViVMQuickMigrationSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/restore/instantRecovery/vSphere/vm/{mount_id}/migrate".format(
            mount_id=quote(str(mount_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SessionModel | None:
    if response.status_code == 200:
        response_200 = SessionModel.from_dict(response.json())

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
) -> Response[Error | SessionModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mount_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ViVMQuickMigrationSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Start Migrating Machine to VMware vSphere

     The HTTP POST request to the `/api/v1/restore/instantRecovery/vSphere/vm/{mountId}/migrate` endpoint
    starts migrating the machine for which you have started Instant Recovery, using the specified mount
    point. <p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        mount_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ViVMQuickMigrationSpec): Migration settings.

            Note: `targetNamespace` specifies the VCF Automation namespace into which Veeam Backup &
            Replication imports the migrated VM. The property must be an inventory object with
            `platform` set to `VcfAutomation` and `type` set to `Namespace`. The property does not
            depend on `resourcePool`: a namespace is backed by a resource pool, but a resource pool is
            not a namespace, so specifying only the resource pool does not request a namespace. If you
            omit `targetNamespace`, Veeam Backup & Replication takes the namespace from
            `resourcePool`. If the resource pool backs no namespace, the operation is an ordinary
            VMware vSphere migration. Specify the namespace object as the inventory returns it:
            `objectId` contains the VCF Automation CCI ID of the namespace, and `urn` identifies the
            VCF Automation server that publishes the namespace. A namespace ID is unique only within
            one VCF Automation server, so Veeam Backup & Replication rejects a URN that does not
            identify a server.

            Note: `storagePolicy` specifies the storage policy for the migrated VM and must be an
            inventory object of the `StoragePolicy` type: a VMware vSphere policy or a policy of
            `targetNamespace`. The policy applies to the VM and to each of its disks. If you omit the
            property, Veeam Backup & Replication uses the storage policy of the selected `datastore`.
            If you migrate the VM into `targetNamespace`, the policy must be one of the policies of
            the namespace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        mount_id=mount_id,
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mount_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ViVMQuickMigrationSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Start Migrating Machine to VMware vSphere

     The HTTP POST request to the `/api/v1/restore/instantRecovery/vSphere/vm/{mountId}/migrate` endpoint
    starts migrating the machine for which you have started Instant Recovery, using the specified mount
    point. <p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        mount_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ViVMQuickMigrationSpec): Migration settings.

            Note: `targetNamespace` specifies the VCF Automation namespace into which Veeam Backup &
            Replication imports the migrated VM. The property must be an inventory object with
            `platform` set to `VcfAutomation` and `type` set to `Namespace`. The property does not
            depend on `resourcePool`: a namespace is backed by a resource pool, but a resource pool is
            not a namespace, so specifying only the resource pool does not request a namespace. If you
            omit `targetNamespace`, Veeam Backup & Replication takes the namespace from
            `resourcePool`. If the resource pool backs no namespace, the operation is an ordinary
            VMware vSphere migration. Specify the namespace object as the inventory returns it:
            `objectId` contains the VCF Automation CCI ID of the namespace, and `urn` identifies the
            VCF Automation server that publishes the namespace. A namespace ID is unique only within
            one VCF Automation server, so Veeam Backup & Replication rejects a URN that does not
            identify a server.

            Note: `storagePolicy` specifies the storage policy for the migrated VM and must be an
            inventory object of the `StoragePolicy` type: a VMware vSphere policy or a policy of
            `targetNamespace`. The policy applies to the VM and to each of its disks. If you omit the
            property, Veeam Backup & Replication uses the storage policy of the selected `datastore`.
            If you migrate the VM into `targetNamespace`, the policy must be one of the policies of
            the namespace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return sync_detailed(
        mount_id=mount_id,
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    mount_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ViVMQuickMigrationSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Start Migrating Machine to VMware vSphere

     The HTTP POST request to the `/api/v1/restore/instantRecovery/vSphere/vm/{mountId}/migrate` endpoint
    starts migrating the machine for which you have started Instant Recovery, using the specified mount
    point. <p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        mount_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ViVMQuickMigrationSpec): Migration settings.

            Note: `targetNamespace` specifies the VCF Automation namespace into which Veeam Backup &
            Replication imports the migrated VM. The property must be an inventory object with
            `platform` set to `VcfAutomation` and `type` set to `Namespace`. The property does not
            depend on `resourcePool`: a namespace is backed by a resource pool, but a resource pool is
            not a namespace, so specifying only the resource pool does not request a namespace. If you
            omit `targetNamespace`, Veeam Backup & Replication takes the namespace from
            `resourcePool`. If the resource pool backs no namespace, the operation is an ordinary
            VMware vSphere migration. Specify the namespace object as the inventory returns it:
            `objectId` contains the VCF Automation CCI ID of the namespace, and `urn` identifies the
            VCF Automation server that publishes the namespace. A namespace ID is unique only within
            one VCF Automation server, so Veeam Backup & Replication rejects a URN that does not
            identify a server.

            Note: `storagePolicy` specifies the storage policy for the migrated VM and must be an
            inventory object of the `StoragePolicy` type: a VMware vSphere policy or a policy of
            `targetNamespace`. The policy applies to the VM and to each of its disks. If you omit the
            property, Veeam Backup & Replication uses the storage policy of the selected `datastore`.
            If you migrate the VM into `targetNamespace`, the policy must be one of the policies of
            the namespace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        mount_id=mount_id,
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mount_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: ViVMQuickMigrationSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Start Migrating Machine to VMware vSphere

     The HTTP POST request to the `/api/v1/restore/instantRecovery/vSphere/vm/{mountId}/migrate` endpoint
    starts migrating the machine for which you have started Instant Recovery, using the specified mount
    point. <p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        mount_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (ViVMQuickMigrationSpec): Migration settings.

            Note: `targetNamespace` specifies the VCF Automation namespace into which Veeam Backup &
            Replication imports the migrated VM. The property must be an inventory object with
            `platform` set to `VcfAutomation` and `type` set to `Namespace`. The property does not
            depend on `resourcePool`: a namespace is backed by a resource pool, but a resource pool is
            not a namespace, so specifying only the resource pool does not request a namespace. If you
            omit `targetNamespace`, Veeam Backup & Replication takes the namespace from
            `resourcePool`. If the resource pool backs no namespace, the operation is an ordinary
            VMware vSphere migration. Specify the namespace object as the inventory returns it:
            `objectId` contains the VCF Automation CCI ID of the namespace, and `urn` identifies the
            VCF Automation server that publishes the namespace. A namespace ID is unique only within
            one VCF Automation server, so Veeam Backup & Replication rejects a URN that does not
            identify a server.

            Note: `storagePolicy` specifies the storage policy for the migrated VM and must be an
            inventory object of the `StoragePolicy` type: a VMware vSphere policy or a policy of
            `targetNamespace`. The policy applies to the VM and to each of its disks. If you omit the
            property, Veeam Backup & Replication uses the storage policy of the selected `datastore`.
            If you migrate the VM into `targetNamespace`, the policy must be one of the policies of
            the namespace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            mount_id=mount_id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
