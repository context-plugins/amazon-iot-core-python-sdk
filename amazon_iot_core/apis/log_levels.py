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
from ..errors.get_log_levels_by_resource_types_error import (
    GetLogLevelsByResourceTypesErrorBody,
    get_log_levels_by_resource_types_error_mapper,
)
from ..errors.get_resource_log_level_error import GetResourceLogLevelErrorBody, get_resource_log_level_error_mapper
from ..errors.put_resource_log_level_error import PutResourceLogLevelErrorBody, put_resource_log_level_error_mapper
from ..errors.reset_all_resource_log_levels_error import (
    ResetAllResourceLogLevelsErrorBody,
    reset_all_resource_log_levels_error_mapper,
)
from ..errors.reset_resource_log_level_error import (
    ResetResourceLogLevelErrorBody,
    reset_resource_log_level_error_mapper,
)
from ..errors.update_log_levels_by_resource_types_error import (
    UpdateLogLevelsByResourceTypesErrorBody,
    update_log_levels_by_resource_types_error_mapper,
)
from ..models.get_log_levels_by_resource_types_response import (
    GetLogLevelsByResourceTypesResponse,
    GetLogLevelsByResourceTypesResponseDict,
)
from ..models.get_resource_log_level_response import GetResourceLogLevelResponse
from ..models.log_levels_request_put_resource_log_level import (
    LogLevelsRequestPutResourceLogLevel,
    LogLevelsRequestPutResourceLogLevelDict,
)
from ..server.server import Server


class LogLevels:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogLevelsWithRawResponse(client, server, auth)

    def get_log_levels_by_resource_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLogLevelsByResourceTypesResponse:
        """Returns current default log levels or log levels by resource types. Based on the resource type, log levels
        can be returned for wireless device, wireless gateway, or FUOTA task log options.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_log_levels_by_resource_types(request_options=request_options))

    def get_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourceLogLevelResponse:
        """Fetches the log-level override, if any, for a given resource ID and resource type..

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            self._with_raw_response.get_resource_log_level(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    def put_resource_log_level(
        self,
        resource_identifier: str,
        resource_type: str,
        *,
        body: LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sets the log-level override for a resource ID and resource type. A limit of 200 log level override can be set
        per account.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            self._with_raw_response.put_resource_log_level(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    def reset_all_resource_log_levels(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Removes the log-level overrides for all resources; wireless devices, wireless gateways, and FUOTA tasks.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.reset_all_resource_log_levels(request_options=request_options))

    def reset_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the log-level override, if any, for a specific resource ID and resource type. It can be used for a
        wireless device, a wireless gateway, or a FUOTA task.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            self._with_raw_response.reset_resource_log_level(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    def update_log_levels_by_resource_types(
        self,
        *,
        body: GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Set default log level, or log levels by resource types. This can be for wireless device, wireless gateway, or
        FUOTA task log options, and is used to control the log messages that'll be displayed in CloudWatch.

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
        return unwrap(
            self._with_raw_response.update_log_levels_by_resource_types(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LogLevelsWithRawResponse:
        return self._with_raw_response


class AsyncLogLevels:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogLevelsWithRawResponse(client, server, auth)

    async def get_log_levels_by_resource_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLogLevelsByResourceTypesResponse:
        """Returns current default log levels or log levels by resource types. Based on the resource type, log levels
        can be returned for wireless device, wireless gateway, or FUOTA task log options.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_log_levels_by_resource_types(request_options=request_options))

    async def get_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourceLogLevelResponse:
        """Fetches the log-level override, if any, for a given resource ID and resource type..

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            await self._with_raw_response.get_resource_log_level(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    async def put_resource_log_level(
        self,
        resource_identifier: str,
        resource_type: str,
        *,
        body: LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Sets the log-level override for a resource ID and resource type. A limit of 200 log level override can be set
        per account.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            await self._with_raw_response.put_resource_log_level(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    async def reset_all_resource_log_levels(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the log-level overrides for all resources; wireless devices, wireless gateways, and FUOTA tasks.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.reset_all_resource_log_levels(request_options=request_options))

    async def reset_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the log-level override, if any, for a specific resource ID and resource type. It can be used for a
        wireless device, a wireless gateway, or a FUOTA task.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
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
            await self._with_raw_response.reset_resource_log_level(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    async def update_log_levels_by_resource_types(
        self,
        *,
        body: GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Set default log level, or log levels by resource types. This can be for wireless device, wireless gateway, or
        FUOTA task log options, and is used to control the log messages that'll be displayed in CloudWatch.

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
        return unwrap(
            await self._with_raw_response.update_log_levels_by_resource_types(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLogLevelsWithRawResponse:
        return self._with_raw_response


class LogLevelsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_log_levels_by_resource_types(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLogLevelsByResourceTypesResponse, GetLogLevelsByResourceTypesErrorBody]:
        """Returns current default log levels or log levels by resource types. Based on the resource type, log levels
        can be returned for wireless device, wireless gateway, or FUOTA task log options.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/log-levels"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLogLevelsByResourceTypesResponse],
            error_mapper=get_log_levels_by_resource_types_error_mapper,
            request_options=request_options,
        )

    def get_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceLogLevelResponse, GetResourceLogLevelErrorBody]:
        """Fetches the log-level override, if any, for a given resource ID and resource type..

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceLogLevelResponse],
            error_mapper=get_resource_log_level_error_mapper,
            request_options=request_options,
        )

    def put_resource_log_level(
        self,
        resource_identifier: str,
        resource_type: str,
        *,
        body: LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutResourceLogLevelErrorBody]:
        """Sets the log-level override for a resource ID and resource type. A limit of 200 log level override can be set
        per account.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_resource_log_level_error_mapper,
            request_options=request_options,
        )

    def reset_all_resource_log_levels(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ResetAllResourceLogLevelsErrorBody]:
        """Removes the log-level overrides for all resources; wireless devices, wireless gateways, and FUOTA tasks.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/log-levels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=reset_all_resource_log_levels_error_mapper,
            request_options=request_options,
        )

    def reset_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ResetResourceLogLevelErrorBody]:
        """Removes the log-level override, if any, for a specific resource ID and resource type. It can be used for a
        wireless device, a wireless gateway, or a FUOTA task.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=reset_resource_log_level_error_mapper,
            request_options=request_options,
        )

    def update_log_levels_by_resource_types(
        self,
        *,
        body: GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLogLevelsByResourceTypesErrorBody]:
        """Set default log level, or log levels by resource types. This can be for wireless device, wireless gateway, or
        FUOTA task log options, and is used to control the log messages that'll be displayed in CloudWatch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/log-levels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_log_levels_by_resource_types_error_mapper,
            request_options=request_options,
        )


class AsyncLogLevelsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_log_levels_by_resource_types(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLogLevelsByResourceTypesResponse, GetLogLevelsByResourceTypesErrorBody]:
        """Returns current default log levels or log levels by resource types. Based on the resource type, log levels
        can be returned for wireless device, wireless gateway, or FUOTA task log options.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/log-levels"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLogLevelsByResourceTypesResponse],
            error_mapper=get_log_levels_by_resource_types_error_mapper,
            request_options=request_options,
        )

    async def get_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceLogLevelResponse, GetResourceLogLevelErrorBody]:
        """Fetches the log-level override, if any, for a given resource ID and resource type..

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceLogLevelResponse],
            error_mapper=get_resource_log_level_error_mapper,
            request_options=request_options,
        )

    async def put_resource_log_level(
        self,
        resource_identifier: str,
        resource_type: str,
        *,
        body: LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutResourceLogLevelErrorBody]:
        """Sets the log-level override for a resource ID and resource type. A limit of 200 log level override can be set
        per account.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_resource_log_level_error_mapper,
            request_options=request_options,
        )

    async def reset_all_resource_log_levels(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ResetAllResourceLogLevelsErrorBody]:
        """Removes the log-level overrides for all resources; wireless devices, wireless gateways, and FUOTA tasks.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/log-levels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=reset_all_resource_log_levels_error_mapper,
            request_options=request_options,
        )

    async def reset_resource_log_level(
        self, resource_identifier: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ResetResourceLogLevelErrorBody]:
        """Removes the log-level override, if any, for a specific resource ID and resource type. It can be used for a
        wireless device, a wireless gateway, or a FUOTA task.

        Args:
            resource_identifier: Value sent with the request.
            resource_type: The type of resource, which can be WirelessDevice, WirelessGateway, or FuotaTask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/log-levels/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[str]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=reset_resource_log_level_error_mapper,
            request_options=request_options,
        )

    async def update_log_levels_by_resource_types(
        self,
        *,
        body: GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLogLevelsByResourceTypesErrorBody]:
        """Set default log level, or log levels by resource types. This can be for wireless device, wireless gateway, or
        FUOTA task log options, and is used to control the log messages that'll be displayed in CloudWatch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/log-levels"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_log_levels_by_resource_types_error_mapper,
            request_options=request_options,
        )
