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
from ..errors.create_device_profile_error import CreateDeviceProfileErrorBody, create_device_profile_error_mapper
from ..errors.delete_device_profile_error import DeleteDeviceProfileErrorBody, delete_device_profile_error_mapper
from ..errors.get_device_profile_error import GetDeviceProfileErrorBody, get_device_profile_error_mapper
from ..errors.list_device_profiles_error import ListDeviceProfilesErrorBody, list_device_profiles_error_mapper
from ..models.create_device_profile_response import CreateDeviceProfileResponse
from ..models.device_profiles_request import DeviceProfilesRequest, DeviceProfilesRequestDict
from ..models.enums.device_profile_type import DeviceProfileTypeOrStr
from ..models.get_device_profile_response import GetDeviceProfileResponse
from ..models.list_device_profiles_response import ListDeviceProfilesResponse
from ..server.server import Server


class DeviceProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeviceProfilesWithRawResponse(client, server, auth)

    def create_device_profile(
        self,
        *,
        body: DeviceProfilesRequest | DeviceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeviceProfileResponse:
        """Creates a new device profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessConflictException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_device_profile(body=body, request_options=request_options))

    def delete_device_profile(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a device profile.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_device_profile(id_, request_options=request_options))

    def get_device_profile(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeviceProfileResponse:
        """Gets information about a device profile.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_device_profile(id_, request_options=request_options))

    def list_device_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        device_profile_type: DeviceProfileTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDeviceProfilesResponse:
        """Lists the device profiles registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            device_profile_type: A filter to list only device profiles that use this type, which can be LoRaWAN or
                Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_device_profiles(
                next_token=next_token,
                max_results=max_results,
                device_profile_type=device_profile_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DeviceProfilesWithRawResponse:
        return self._with_raw_response


class AsyncDeviceProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeviceProfilesWithRawResponse(client, server, auth)

    async def create_device_profile(
        self,
        *,
        body: DeviceProfilesRequest | DeviceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeviceProfileResponse:
        """Creates a new device profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessConflictException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_device_profile(body=body, request_options=request_options))

    async def delete_device_profile(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a device profile.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_device_profile(id_, request_options=request_options))

    async def get_device_profile(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeviceProfileResponse:
        """Gets information about a device profile.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_device_profile(id_, request_options=request_options))

    async def list_device_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        device_profile_type: DeviceProfileTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDeviceProfilesResponse:
        """Lists the device profiles registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            device_profile_type: A filter to list only device profiles that use this type, which can be LoRaWAN or
                Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_device_profiles(
                next_token=next_token,
                max_results=max_results,
                device_profile_type=device_profile_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDeviceProfilesWithRawResponse:
        return self._with_raw_response


class DeviceProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_device_profile(
        self,
        *,
        body: DeviceProfilesRequest | DeviceProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceProfileResponse, CreateDeviceProfileErrorBody]:
        """Creates a new device profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/device-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeviceProfilesRequest | DeviceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeviceProfileResponse],
            error_mapper=create_device_profile_error_mapper,
            request_options=request_options,
        )

    def delete_device_profile(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDeviceProfileErrorBody]:
        """Deletes a device profile.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/device-profiles/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_device_profile_error_mapper,
            request_options=request_options,
        )

    def get_device_profile(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeviceProfileResponse, GetDeviceProfileErrorBody]:
        """Gets information about a device profile.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/device-profiles/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeviceProfileResponse],
            error_mapper=get_device_profile_error_mapper,
            request_options=request_options,
        )

    def list_device_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        device_profile_type: DeviceProfileTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceProfilesResponse, ListDeviceProfilesErrorBody]:
        """Lists the device profiles registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            device_profile_type: A filter to list only device profiles that use this type, which can be LoRaWAN or
                Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/device-profiles"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[DeviceProfileTypeOrStr | None]("deviceProfileType", device_profile_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDeviceProfilesResponse],
            error_mapper=list_device_profiles_error_mapper,
            request_options=request_options,
        )


class AsyncDeviceProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_device_profile(
        self,
        *,
        body: DeviceProfilesRequest | DeviceProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceProfileResponse, CreateDeviceProfileErrorBody]:
        """Creates a new device profile.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/device-profiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeviceProfilesRequest | DeviceProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeviceProfileResponse],
            error_mapper=create_device_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_device_profile(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDeviceProfileErrorBody]:
        """Deletes a device profile.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/device-profiles/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_device_profile_error_mapper,
            request_options=request_options,
        )

    async def get_device_profile(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeviceProfileResponse, GetDeviceProfileErrorBody]:
        """Gets information about a device profile.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/device-profiles/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeviceProfileResponse],
            error_mapper=get_device_profile_error_mapper,
            request_options=request_options,
        )

    async def list_device_profiles(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        device_profile_type: DeviceProfileTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceProfilesResponse, ListDeviceProfilesErrorBody]:
        """Lists the device profiles registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            device_profile_type: A filter to list only device profiles that use this type, which can be LoRaWAN or
                Sidewalk.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/device-profiles"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[DeviceProfileTypeOrStr | None]("deviceProfileType", device_profile_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDeviceProfilesResponse],
            error_mapper=list_device_profiles_error_mapper,
            request_options=request_options,
        )
