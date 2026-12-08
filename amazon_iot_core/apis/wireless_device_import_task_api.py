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
from ..errors.delete_wireless_device_import_task_error import (
    DeleteWirelessDeviceImportTaskErrorBody,
    delete_wireless_device_import_task_error_mapper,
)
from ..errors.get_wireless_device_import_task_error import (
    GetWirelessDeviceImportTaskErrorBody,
    get_wireless_device_import_task_error_mapper,
)
from ..errors.list_devices_for_wireless_device_import_task_error import (
    ListDevicesForWirelessDeviceImportTaskErrorBody,
    list_devices_for_wireless_device_import_task_error_mapper,
)
from ..errors.list_wireless_device_import_tasks2_error import (
    ListWirelessDeviceImportTasks2ErrorBody,
    list_wireless_device_import_tasks2_error_mapper,
)
from ..errors.start_wireless_device_import_task_error import (
    StartWirelessDeviceImportTaskErrorBody,
    start_wireless_device_import_task_error_mapper,
)
from ..errors.update_wireless_device_import_task_error import (
    UpdateWirelessDeviceImportTaskErrorBody,
    update_wireless_device_import_task_error_mapper,
)
from ..models.enums.status_list_devices_for_wireless_device_import_task import (
    StatusListDevicesForWirelessDeviceImportTaskOrStr,
)
from ..models.get_wireless_device_import_task_response import GetWirelessDeviceImportTaskResponse
from ..models.list_devices_for_wireless_device_import_task_response import (
    ListDevicesForWirelessDeviceImportTaskResponse,
)
from ..models.list_wireless_device_import_tasks_response import ListWirelessDeviceImportTasksResponse
from ..models.start_wireless_device_import_task_response import StartWirelessDeviceImportTaskResponse
from ..models.wireless_device_import_task_request import (
    WirelessDeviceImportTaskRequest,
    WirelessDeviceImportTaskRequestDict,
)
from ..models.wireless_device_import_task_request_start_wireless_device_import_task import (
    WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask,
    WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict,
)
from ..server.server import Server


class WirelessDeviceImportTaskApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WirelessDeviceImportTaskApiWithRawResponse(client, server, auth)

    def delete_wireless_device_import_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an import task.

        Args:
            id_: The unique identifier of the import task to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_wireless_device_import_task(id_, request_options=request_options))

    def get_wireless_device_import_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessDeviceImportTaskResponse:
        """Get information about an import task and count of device onboarding summary information for the import task.

        Args:
            id_: The identifier of the import task for which information is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_wireless_device_import_task(id_, request_options=request_options))

    def list_devices_for_wireless_device_import_task(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListDevicesForWirelessDeviceImportTaskOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDevicesForWirelessDeviceImportTaskResponse:
        """List the Sidewalk devices in an import task and their onboarding status.

        Args:
            id_: The identifier of the import task for which wireless devices are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            status: The status of the devices in the import task.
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
            self._with_raw_response.list_devices_for_wireless_device_import_task(
                id_, max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    def list_wireless_device_import_tasks2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWirelessDeviceImportTasksResponse:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            self._with_raw_response.list_wireless_device_import_tasks2(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def start_wireless_device_import_task(
        self,
        *,
        body: (
            WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
            | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartWirelessDeviceImportTaskResponse:
        """Start import task for provisioning Sidewalk devices in bulk using an S3 CSV file.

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
            self._with_raw_response.start_wireless_device_import_task(body=body, request_options=request_options)
        )

    def update_wireless_device_import_task(
        self,
        id_: str,
        *,
        body: WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an import task to add more devices to the task.

        Args:
            id_: The identifier of the import task to be updated.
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
            self._with_raw_response.update_wireless_device_import_task(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> WirelessDeviceImportTaskApiWithRawResponse:
        return self._with_raw_response


class AsyncWirelessDeviceImportTaskApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWirelessDeviceImportTaskApiWithRawResponse(client, server, auth)

    async def delete_wireless_device_import_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an import task.

        Args:
            id_: The unique identifier of the import task to be deleted.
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
            await self._with_raw_response.delete_wireless_device_import_task(id_, request_options=request_options)
        )

    async def get_wireless_device_import_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessDeviceImportTaskResponse:
        """Get information about an import task and count of device onboarding summary information for the import task.

        Args:
            id_: The identifier of the import task for which information is requested.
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
            await self._with_raw_response.get_wireless_device_import_task(id_, request_options=request_options)
        )

    async def list_devices_for_wireless_device_import_task(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListDevicesForWirelessDeviceImportTaskOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDevicesForWirelessDeviceImportTaskResponse:
        """List the Sidewalk devices in an import task and their onboarding status.

        Args:
            id_: The identifier of the import task for which wireless devices are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            status: The status of the devices in the import task.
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
            await self._with_raw_response.list_devices_for_wireless_device_import_task(
                id_, max_results=max_results, next_token=next_token, status=status, request_options=request_options
            ),
        )

    async def list_wireless_device_import_tasks2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWirelessDeviceImportTasksResponse:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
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
            await self._with_raw_response.list_wireless_device_import_tasks2(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def start_wireless_device_import_task(
        self,
        *,
        body: (
            WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
            | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartWirelessDeviceImportTaskResponse:
        """Start import task for provisioning Sidewalk devices in bulk using an S3 CSV file.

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
            await self._with_raw_response.start_wireless_device_import_task(body=body, request_options=request_options)
        )

    async def update_wireless_device_import_task(
        self,
        id_: str,
        *,
        body: WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an import task to add more devices to the task.

        Args:
            id_: The identifier of the import task to be updated.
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
            await self._with_raw_response.update_wireless_device_import_task(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWirelessDeviceImportTaskApiWithRawResponse:
        return self._with_raw_response


class WirelessDeviceImportTaskApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_wireless_device_import_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessDeviceImportTaskErrorBody]:
        """Delete an import task.

        Args:
            id_: The unique identifier of the import task to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    def get_wireless_device_import_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessDeviceImportTaskResponse, GetWirelessDeviceImportTaskErrorBody]:
        """Get information about an import task and count of device onboarding summary information for the import task.

        Args:
            id_: The identifier of the import task for which information is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessDeviceImportTaskResponse],
            error_mapper=get_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    def list_devices_for_wireless_device_import_task(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListDevicesForWirelessDeviceImportTaskOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevicesForWirelessDeviceImportTaskResponse, ListDevicesForWirelessDeviceImportTaskErrorBody]:
        """List the Sidewalk devices in an import task and their onboarding status.

        Args:
            id_: The identifier of the import task for which wireless devices are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            status: The status of the devices in the import task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_task"),
            query_params=[
                param[str]("id", id_),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListDevicesForWirelessDeviceImportTaskOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDevicesForWirelessDeviceImportTaskResponse],
            error_mapper=list_devices_for_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    def list_wireless_device_import_tasks2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasks2ErrorBody]:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_tasks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWirelessDeviceImportTasksResponse],
            error_mapper=list_wireless_device_import_tasks2_error_mapper,
            request_options=request_options,
        )

    def start_wireless_device_import_task(
        self,
        *,
        body: (
            WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
            | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWirelessDeviceImportTaskResponse, StartWirelessDeviceImportTaskErrorBody]:
        """Start import task for provisioning Sidewalk devices in bulk using an S3 CSV file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless_device_import_task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
                    | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartWirelessDeviceImportTaskResponse],
            error_mapper=start_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    def update_wireless_device_import_task(
        self,
        id_: str,
        *,
        body: WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessDeviceImportTaskErrorBody]:
        """Update an import task to add more devices to the task.

        Args:
            id_: The identifier of the import task to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )


class AsyncWirelessDeviceImportTaskApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_wireless_device_import_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessDeviceImportTaskErrorBody]:
        """Delete an import task.

        Args:
            id_: The unique identifier of the import task to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_device_import_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessDeviceImportTaskResponse, GetWirelessDeviceImportTaskErrorBody]:
        """Get information about an import task and count of device onboarding summary information for the import task.

        Args:
            id_: The identifier of the import task for which information is requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessDeviceImportTaskResponse],
            error_mapper=get_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    async def list_devices_for_wireless_device_import_task(
        self,
        id_: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        status: StatusListDevicesForWirelessDeviceImportTaskOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDevicesForWirelessDeviceImportTaskResponse, ListDevicesForWirelessDeviceImportTaskErrorBody]:
        """List the Sidewalk devices in an import task and their onboarding status.

        Args:
            id_: The identifier of the import task for which wireless devices are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            status: The status of the devices in the import task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_task"),
            query_params=[
                param[str]("id", id_),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[StatusListDevicesForWirelessDeviceImportTaskOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDevicesForWirelessDeviceImportTaskResponse],
            error_mapper=list_devices_for_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    async def list_wireless_device_import_tasks2(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasks2ErrorBody]:
        """List of import tasks and summary information of onboarding status of devices in each import task.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless_device_import_tasks"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWirelessDeviceImportTasksResponse],
            error_mapper=list_wireless_device_import_tasks2_error_mapper,
            request_options=request_options,
        )

    async def start_wireless_device_import_task(
        self,
        *,
        body: (
            WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
            | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartWirelessDeviceImportTaskResponse, StartWirelessDeviceImportTaskErrorBody]:
        """Start import task for provisioning Sidewalk devices in bulk using an S3 CSV file.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless_device_import_task"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask
                    | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartWirelessDeviceImportTaskResponse],
            error_mapper=start_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )

    async def update_wireless_device_import_task(
        self,
        id_: str,
        *,
        body: WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessDeviceImportTaskErrorBody]:
        """Update an import task to add more devices to the task.

        Args:
            id_: The identifier of the import task to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless_device_import_task/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_wireless_device_import_task_error_mapper,
            request_options=request_options,
        )
