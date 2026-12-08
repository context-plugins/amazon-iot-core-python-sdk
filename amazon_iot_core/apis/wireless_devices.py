from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_wireless_device_with_fuota_task2_error import (
    AssociateWirelessDeviceWithFuotaTask2ErrorBody,
    associate_wireless_device_with_fuota_task2_error_mapper,
)
from ..errors.associate_wireless_device_with_multicast_group2_error import (
    AssociateWirelessDeviceWithMulticastGroup2ErrorBody,
    associate_wireless_device_with_multicast_group2_error_mapper,
)
from ..errors.create_wireless_device_error import CreateWirelessDeviceErrorBody, create_wireless_device_error_mapper
from ..errors.delete_wireless_device_error import DeleteWirelessDeviceErrorBody, delete_wireless_device_error_mapper
from ..errors.disassociate_wireless_device_from_fuota_task_error import (
    DisassociateWirelessDeviceFromFuotaTaskErrorBody,
    disassociate_wireless_device_from_fuota_task_error_mapper,
)
from ..errors.disassociate_wireless_device_from_multicast_group_error import (
    DisassociateWirelessDeviceFromMulticastGroupErrorBody,
    disassociate_wireless_device_from_multicast_group_error_mapper,
)
from ..errors.get_wireless_device_error import GetWirelessDeviceErrorBody, get_wireless_device_error_mapper
from ..errors.list_wireless_devices_error import ListWirelessDevicesErrorBody, list_wireless_devices_error_mapper
from ..errors.update_wireless_device_error import UpdateWirelessDeviceErrorBody, update_wireless_device_error_mapper
from ..models.create_wireless_device_response import CreateWirelessDeviceResponse
from ..models.enums.identifier_type_aws_io_t_wireless_devices_api import IdentifierTypeAwsIoTWirelessDevicesApiOrStr
from ..models.enums.wireless_device_type import WirelessDeviceTypeOrStr
from ..models.fuota_tasks_wireless_device_request import (
    FuotaTasksWirelessDeviceRequest,
    FuotaTasksWirelessDeviceRequestDict,
)
from ..models.get_wireless_device_response import GetWirelessDeviceResponse
from ..models.list_wireless_devices_response import ListWirelessDevicesResponse
from ..models.multicast_groups_wireless_device_request import (
    MulticastGroupsWirelessDeviceRequest,
    MulticastGroupsWirelessDeviceRequestDict,
)
from ..models.wireless_devices_request import WirelessDevicesRequest, WirelessDevicesRequestDict
from ..models.wireless_devices_request_update_wireless_device import (
    WirelessDevicesRequestUpdateWirelessDevice,
    WirelessDevicesRequestUpdateWirelessDeviceDict,
)
from ..server.server import Server


class WirelessDevices:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WirelessDevicesWithRawResponse(client, server, auth)

    def associate_wireless_device_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_wireless_device_with_fuota_task2(
                id_, body=body, request_options=request_options
            ),
        )

    def associate_wireless_device_with_multicast_group2(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_wireless_device_with_multicast_group2(
                id_, body=body, request_options=request_options
            ),
        )

    def create_wireless_device(
        self,
        *,
        body: WirelessDevicesRequest | WirelessDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWirelessDeviceResponse:
        """Provisions a wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_wireless_device(body=body, request_options=request_options))

    def delete_wireless_device(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless device.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_wireless_device(id_, request_options=request_options))

    def disassociate_wireless_device_from_fuota_task(
        self, id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from a FUOTA task.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_wireless_device_from_fuota_task(
                id_, wireless_device_id, request_options=request_options
            ),
        )

    def disassociate_wireless_device_from_multicast_group(
        self, id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from a multicast group.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_wireless_device_from_multicast_group(
                id_, wireless_device_id, request_options=request_options
            ),
        )

    def get_wireless_device(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessDevicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWirelessDeviceResponse:
        """Gets information about a wireless device.

        Args:
            identifier: The identifier of the wireless device to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_wireless_device(identifier, identifier_type, request_options=request_options)
        )

    def list_wireless_devices(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        destination_name: str | None = None,
        device_profile_id: str | None = None,
        service_profile_id: str | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        fuota_task_id: str | None = None,
        multicast_group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWirelessDevicesResponse:
        """Lists the wireless devices registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            destination_name: A filter to list only the wireless devices that use as uplink destination.
            device_profile_id: A filter to list only the wireless devices that use this device profile.
            service_profile_id: A filter to list only the wireless devices that use this service profile.
            wireless_device_type: A filter to list only the wireless devices that use this wireless device type.
            fuota_task_id: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_wireless_devices(
                max_results=max_results,
                next_token=next_token,
                destination_name=destination_name,
                device_profile_id=device_profile_id,
                service_profile_id=service_profile_id,
                wireless_device_type=wireless_device_type,
                fuota_task_id=fuota_task_id,
                multicast_group_id=multicast_group_id,
                request_options=request_options,
            ),
        )

    def update_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a wireless device.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_wireless_device(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WirelessDevicesWithRawResponse:
        return self._with_raw_response


class AsyncWirelessDevices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWirelessDevicesWithRawResponse(client, server, auth)

    async def associate_wireless_device_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_wireless_device_with_fuota_task2(
                id_, body=body, request_options=request_options
            ),
        )

    async def associate_wireless_device_with_multicast_group2(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_wireless_device_with_multicast_group2(
                id_, body=body, request_options=request_options
            ),
        )

    async def create_wireless_device(
        self,
        *,
        body: WirelessDevicesRequest | WirelessDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWirelessDeviceResponse:
        """Provisions a wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_wireless_device(body=body, request_options=request_options))

    async def delete_wireless_device(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless device.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_wireless_device(id_, request_options=request_options))

    async def disassociate_wireless_device_from_fuota_task(
        self, id_: str, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from a FUOTA task.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_wireless_device_from_fuota_task(
                id_, wireless_device_id, request_options=request_options
            ),
        )

    async def disassociate_wireless_device_from_multicast_group(
        self, id_: str, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless device from a multicast group.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_wireless_device_from_multicast_group(
                id_, wireless_device_id, request_options=request_options
            ),
        )

    async def get_wireless_device(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessDevicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWirelessDeviceResponse:
        """Gets information about a wireless device.

        Args:
            identifier: The identifier of the wireless device to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_wireless_device(
                identifier, identifier_type, request_options=request_options
            ),
        )

    async def list_wireless_devices(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        destination_name: str | None = None,
        device_profile_id: str | None = None,
        service_profile_id: str | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        fuota_task_id: str | None = None,
        multicast_group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWirelessDevicesResponse:
        """Lists the wireless devices registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            destination_name: A filter to list only the wireless devices that use as uplink destination.
            device_profile_id: A filter to list only the wireless devices that use this device profile.
            service_profile_id: A filter to list only the wireless devices that use this service profile.
            wireless_device_type: A filter to list only the wireless devices that use this wireless device type.
            fuota_task_id: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_wireless_devices(
                max_results=max_results,
                next_token=next_token,
                destination_name=destination_name,
                device_profile_id=device_profile_id,
                service_profile_id=service_profile_id,
                wireless_device_type=wireless_device_type,
                fuota_task_id=fuota_task_id,
                multicast_group_id=multicast_group_id,
                request_options=request_options,
            ),
        )

    async def update_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a wireless device.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_wireless_device(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWirelessDevicesWithRawResponse:
        return self._with_raw_response


class WirelessDevicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_wireless_device_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTask2ErrorBody]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_fuota_task2_error_mapper,
            request_options=request_options,
        )

    def associate_wireless_device_with_multicast_group2(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroup2ErrorBody]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_multicast_group2_error_mapper,
            request_options=request_options,
        )

    def create_wireless_device(
        self,
        *,
        body: WirelessDevicesRequest | WirelessDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessDeviceResponse, CreateWirelessDeviceErrorBody]:
        """Provisions a wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesRequest | WirelessDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWirelessDeviceResponse],
            error_mapper=create_wireless_device_error_mapper,
            request_options=request_options,
        )

    def delete_wireless_device(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessDeviceErrorBody]:
        """Deletes a wireless device.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_device_error_mapper,
            request_options=request_options,
        )

    def disassociate_wireless_device_from_fuota_task(
        self, id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromFuotaTaskErrorBody]:
        """Disassociates a wireless device from a FUOTA task.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-devices/{WirelessDeviceId}"),
            path_params=[param[str]("Id", id_), param[str]("WirelessDeviceId", wireless_device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_fuota_task_error_mapper,
            request_options=request_options,
        )

    def disassociate_wireless_device_from_multicast_group(
        self, id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromMulticastGroupErrorBody]:
        """Disassociates a wireless device from a multicast group.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-devices/{WirelessDeviceId}"),
            path_params=[param[str]("Id", id_), param[str]("WirelessDeviceId", wireless_device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_multicast_group_error_mapper,
            request_options=request_options,
        )

    def get_wireless_device(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessDevicesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWirelessDeviceResponse, GetWirelessDeviceErrorBody]:
        """Gets information about a wireless device.

        Args:
            identifier: The identifier of the wireless device to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[IdentifierTypeAwsIoTWirelessDevicesApiOrStr]("identifierType", identifier_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessDeviceResponse],
            error_mapper=get_wireless_device_error_mapper,
            request_options=request_options,
        )

    def list_wireless_devices(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        destination_name: str | None = None,
        device_profile_id: str | None = None,
        service_profile_id: str | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        fuota_task_id: str | None = None,
        multicast_group_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDevicesResponse, ListWirelessDevicesErrorBody]:
        """Lists the wireless devices registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            destination_name: A filter to list only the wireless devices that use as uplink destination.
            device_profile_id: A filter to list only the wireless devices that use this device profile.
            service_profile_id: A filter to list only the wireless devices that use this service profile.
            wireless_device_type: A filter to list only the wireless devices that use this wireless device type.
            fuota_task_id: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("destinationName", destination_name),
                param[str | None]("deviceProfileId", device_profile_id),
                param[str | None]("serviceProfileId", service_profile_id),
                param[WirelessDeviceTypeOrStr | None]("wirelessDeviceType", wireless_device_type),
                param[str | None]("fuotaTaskId", fuota_task_id),
                param[str | None]("multicastGroupId", multicast_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWirelessDevicesResponse],
            error_mapper=list_wireless_devices_error_mapper,
            request_options=request_options,
        )

    def update_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessDeviceErrorBody]:
        """Updates properties of a wireless device.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-devices/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_wireless_device_error_mapper,
            request_options=request_options,
        )


class AsyncWirelessDevicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_wireless_device_with_fuota_task2(
        self,
        id_: str,
        *,
        body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTask2ErrorBody]:
        """Associate a wireless device with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_fuota_task2_error_mapper,
            request_options=request_options,
        )

    async def associate_wireless_device_with_multicast_group2(
        self,
        id_: str,
        *,
        body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroup2ErrorBody]:
        """Associates a wireless device with a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-device"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_wireless_device_with_multicast_group2_error_mapper,
            request_options=request_options,
        )

    async def create_wireless_device(
        self,
        *,
        body: WirelessDevicesRequest | WirelessDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessDeviceResponse, CreateWirelessDeviceErrorBody]:
        """Provisions a wireless device.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesRequest | WirelessDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWirelessDeviceResponse],
            error_mapper=create_wireless_device_error_mapper,
            request_options=request_options,
        )

    async def delete_wireless_device(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessDeviceErrorBody]:
        """Deletes a wireless device.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_device_error_mapper,
            request_options=request_options,
        )

    async def disassociate_wireless_device_from_fuota_task(
        self, id_: str, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromFuotaTaskErrorBody]:
        """Disassociates a wireless device from a FUOTA task.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}/wireless-devices/{WirelessDeviceId}"),
            path_params=[param[str]("Id", id_), param[str]("WirelessDeviceId", wireless_device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def disassociate_wireless_device_from_multicast_group(
        self, id_: str, wireless_device_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessDeviceFromMulticastGroupErrorBody]:
        """Disassociates a wireless device from a multicast group.

        Args:
            id_: Value sent with the request.
            wireless_device_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}/wireless-devices/{WirelessDeviceId}"),
            path_params=[param[str]("Id", id_), param[str]("WirelessDeviceId", wireless_device_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_device_from_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_device(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessDevicesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWirelessDeviceResponse, GetWirelessDeviceErrorBody]:
        """Gets information about a wireless device.

        Args:
            identifier: The identifier of the wireless device to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[IdentifierTypeAwsIoTWirelessDevicesApiOrStr]("identifierType", identifier_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessDeviceResponse],
            error_mapper=get_wireless_device_error_mapper,
            request_options=request_options,
        )

    async def list_wireless_devices(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        destination_name: str | None = None,
        device_profile_id: str | None = None,
        service_profile_id: str | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        fuota_task_id: str | None = None,
        multicast_group_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDevicesResponse, ListWirelessDevicesErrorBody]:
        """Lists the wireless devices registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            destination_name: A filter to list only the wireless devices that use as uplink destination.
            device_profile_id: A filter to list only the wireless devices that use this device profile.
            service_profile_id: A filter to list only the wireless devices that use this service profile.
            wireless_device_type: A filter to list only the wireless devices that use this wireless device type.
            fuota_task_id: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("destinationName", destination_name),
                param[str | None]("deviceProfileId", device_profile_id),
                param[str | None]("serviceProfileId", service_profile_id),
                param[WirelessDeviceTypeOrStr | None]("wirelessDeviceType", wireless_device_type),
                param[str | None]("fuotaTaskId", fuota_task_id),
                param[str | None]("multicastGroupId", multicast_group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWirelessDevicesResponse],
            error_mapper=list_wireless_devices_error_mapper,
            request_options=request_options,
        )

    async def update_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessDeviceErrorBody]:
        """Updates properties of a wireless device.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-devices/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_wireless_device_error_mapper,
            request_options=request_options,
        )
