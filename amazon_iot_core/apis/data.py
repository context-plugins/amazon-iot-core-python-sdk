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
from ..errors.delete_queued_messages_error import DeleteQueuedMessagesErrorBody, delete_queued_messages_error_mapper
from ..errors.list_queued_messages_error import ListQueuedMessagesErrorBody, list_queued_messages_error_mapper
from ..errors.send_data_to_multicast_group_error import (
    SendDataToMulticastGroupErrorBody,
    send_data_to_multicast_group_error_mapper,
)
from ..errors.send_data_to_wireless_device_error import (
    SendDataToWirelessDeviceErrorBody,
    send_data_to_wireless_device_error_mapper,
)
from ..models.enums.wireless_device_type import WirelessDeviceTypeOrStr
from ..models.list_queued_messages_response import ListQueuedMessagesResponse
from ..models.multicast_groups_data_request import MulticastGroupsDataRequest, MulticastGroupsDataRequestDict
from ..models.send_data_to_multicast_group_response import SendDataToMulticastGroupResponse
from ..models.send_data_to_wireless_device_response import SendDataToWirelessDeviceResponse
from ..models.wireless_devices_data_request import WirelessDevicesDataRequest, WirelessDevicesDataRequestDict
from ..server.server import Server


class Data:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataWithRawResponse(client, server, auth)

    def delete_queued_messages(
        self,
        id_: str,
        message_id: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove queued messages from the downlink queue.

        Args:
            id_: The ID of a given wireless device for which downlink messages will be deleted.
            message_id: If message ID is "*", it cleares the entire downlink queue for a given device, specified by the
                wireless device ID. Otherwise, the downlink message with the specified message ID will be deleted.
            wireless_device_type: The wireless device type, which can be either Sidewalk or LoRaWAN.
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
            self._with_raw_response.delete_queued_messages(
                id_, message_id, wireless_device_type=wireless_device_type, request_options=request_options
            ),
        )

    def list_queued_messages(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueuedMessagesResponse:
        """List queued messages in the downlink queue.

        Args:
            id_: The ID of a given wireless device which the downlink message packets are being sent.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            wireless_device_type: The wireless device type, whic can be either Sidewalk or LoRaWAN.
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
            self._with_raw_response.list_queued_messages(
                id_,
                next_token=next_token,
                max_results=max_results,
                wireless_device_type=wireless_device_type,
                request_options=request_options,
            ),
        )

    def send_data_to_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendDataToMulticastGroupResponse:
        """Sends the specified data to a multicast group.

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
            self._with_raw_response.send_data_to_multicast_group(id_, body=body, request_options=request_options)
        )

    def send_data_to_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SendDataToWirelessDeviceResponse:
        """Sends a decrypted application data frame to a device.

        Args:
            id_: The ID of the wireless device to receive the data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.send_data_to_wireless_device(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DataWithRawResponse:
        return self._with_raw_response


class AsyncData:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataWithRawResponse(client, server, auth)

    async def delete_queued_messages(
        self,
        id_: str,
        message_id: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove queued messages from the downlink queue.

        Args:
            id_: The ID of a given wireless device for which downlink messages will be deleted.
            message_id: If message ID is "*", it cleares the entire downlink queue for a given device, specified by the
                wireless device ID. Otherwise, the downlink message with the specified message ID will be deleted.
            wireless_device_type: The wireless device type, which can be either Sidewalk or LoRaWAN.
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
            await self._with_raw_response.delete_queued_messages(
                id_, message_id, wireless_device_type=wireless_device_type, request_options=request_options
            ),
        )

    async def list_queued_messages(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueuedMessagesResponse:
        """List queued messages in the downlink queue.

        Args:
            id_: The ID of a given wireless device which the downlink message packets are being sent.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            wireless_device_type: The wireless device type, whic can be either Sidewalk or LoRaWAN.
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
            await self._with_raw_response.list_queued_messages(
                id_,
                next_token=next_token,
                max_results=max_results,
                wireless_device_type=wireless_device_type,
                request_options=request_options,
            ),
        )

    async def send_data_to_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendDataToMulticastGroupResponse:
        """Sends the specified data to a multicast group.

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
            await self._with_raw_response.send_data_to_multicast_group(id_, body=body, request_options=request_options)
        )

    async def send_data_to_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SendDataToWirelessDeviceResponse:
        """Sends a decrypted application data frame to a device.

        Args:
            id_: The ID of the wireless device to receive the data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ApiIotwirelessValidationException | ApiIotwirelessResourceNotFoundException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.send_data_to_wireless_device(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDataWithRawResponse:
        return self._with_raw_response


class DataWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_queued_messages(
        self,
        id_: str,
        message_id: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueuedMessagesErrorBody]:
        """Remove queued messages from the downlink queue.

        Args:
            id_: The ID of a given wireless device for which downlink messages will be deleted.
            message_id: If message ID is "*", it cleares the entire downlink queue for a given device, specified by the
                wireless device ID. Otherwise, the downlink message with the specified message ID will be deleted.
            wireless_device_type: The wireless device type, which can be either Sidewalk or LoRaWAN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            query_params=[
                param[str]("messageId", message_id),
                param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_queued_messages_error_mapper,
            request_options=request_options,
        )

    def list_queued_messages(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuedMessagesResponse, ListQueuedMessagesErrorBody]:
        """List queued messages in the downlink queue.

        Args:
            id_: The ID of a given wireless device which the downlink message packets are being sent.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            wireless_device_type: The wireless device type, whic can be either Sidewalk or LoRaWAN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueuedMessagesResponse],
            error_mapper=list_queued_messages_error_mapper,
            request_options=request_options,
        )

    def send_data_to_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDataToMulticastGroupResponse, SendDataToMulticastGroupErrorBody]:
        """Sends the specified data to a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendDataToMulticastGroupResponse],
            error_mapper=send_data_to_multicast_group_error_mapper,
            request_options=request_options,
        )

    def send_data_to_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDataToWirelessDeviceResponse, SendDataToWirelessDeviceErrorBody]:
        """Sends a decrypted application data frame to a device.

        Args:
            id_: The ID of the wireless device to receive the data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SendDataToWirelessDeviceResponse],
            error_mapper=send_data_to_wireless_device_error_mapper,
            request_options=request_options,
        )


class AsyncDataWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_queued_messages(
        self,
        id_: str,
        message_id: str,
        *,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteQueuedMessagesErrorBody]:
        """Remove queued messages from the downlink queue.

        Args:
            id_: The ID of a given wireless device for which downlink messages will be deleted.
            message_id: If message ID is "*", it cleares the entire downlink queue for a given device, specified by the
                wireless device ID. Otherwise, the downlink message with the specified message ID will be deleted.
            wireless_device_type: The wireless device type, which can be either Sidewalk or LoRaWAN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            query_params=[
                param[str]("messageId", message_id),
                param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_queued_messages_error_mapper,
            request_options=request_options,
        )

    async def list_queued_messages(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        wireless_device_type: WirelessDeviceTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueuedMessagesResponse, ListQueuedMessagesErrorBody]:
        """List queued messages in the downlink queue.

        Args:
            id_: The ID of a given wireless device which the downlink message packets are being sent.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            wireless_device_type: The wireless device type, whic can be either Sidewalk or LoRaWAN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[WirelessDeviceTypeOrStr | None]("WirelessDeviceType", wireless_device_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueuedMessagesResponse],
            error_mapper=list_queued_messages_error_mapper,
            request_options=request_options,
        )

    async def send_data_to_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDataToMulticastGroupResponse, SendDataToMulticastGroupErrorBody]:
        """Sends the specified data to a multicast group.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendDataToMulticastGroupResponse],
            error_mapper=send_data_to_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def send_data_to_wireless_device(
        self,
        id_: str,
        *,
        body: WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SendDataToWirelessDeviceResponse, SendDataToWirelessDeviceErrorBody]:
        """Sends a decrypted application data frame to a device.

        Args:
            id_: The ID of the wireless device to receive the data.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-devices/{Id}/data"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SendDataToWirelessDeviceResponse],
            error_mapper=send_data_to_wireless_device_error_mapper,
            request_options=request_options,
        )
