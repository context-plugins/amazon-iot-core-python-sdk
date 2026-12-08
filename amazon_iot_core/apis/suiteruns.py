from __future__ import annotations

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
from ..errors.get_suite_run_error import GetSuiteRunErrorBody, get_suite_run_error_mapper
from ..errors.list_suite_runs_error import ListSuiteRunsErrorBody, list_suite_runs_error_mapper
from ..errors.start_suite_run_error import StartSuiteRunErrorBody, start_suite_run_error_mapper
from ..models.get_suite_run_response import GetSuiteRunResponse
from ..models.list_suite_runs_response import ListSuiteRunsResponse
from ..models.start_suite_run_response import StartSuiteRunResponse
from ..models.suite_definitions_suite_runs_request import (
    SuiteDefinitionsSuiteRunsRequest,
    SuiteDefinitionsSuiteRunsRequestDict,
)
from ..server.server import Server


class Suiteruns:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SuiterunsWithRawResponse(client, server, auth)

    def get_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSuiteRunResponse:
        """Gets information about a Device Advisor test suite run. Requires permission to access the GetSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID for the test suite run.
            suite_run_id: Suite run ID for the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_suite_run(suite_definition_id, suite_run_id, request_options=request_options)
        )

    def list_suite_runs(
        self,
        *,
        suite_definition_id: str | None = None,
        suite_definition_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSuiteRunsResponse:
        """Lists runs of the specified Device Advisor test suite. You can list all runs of the test suite, or the runs
        of a specific version of the test suite. Requires permission to access the ListSuiteRuns action.

        Args:
            suite_definition_id: Lists the test suite runs of the specified test suite based on suite definition ID.
            suite_definition_version: Must be passed along with suiteDefinitionId. Lists the test suite runs of the
                specified test suite based on suite definition version.
            max_results: The maximum number of results to return at once.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_suite_runs(
                suite_definition_id=suite_definition_id,
                suite_definition_version=suite_definition_version,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def start_suite_run(
        self,
        suite_definition_id: str,
        *,
        body: SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartSuiteRunResponse:
        """Starts a Device Advisor test suite run. Requires permission to access the StartSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ValidationException InternalServerException ``error`` is
                ``ApiIotdeviceadvisorConflictException | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_suite_run(suite_definition_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SuiterunsWithRawResponse:
        return self._with_raw_response


class AsyncSuiteruns:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSuiterunsWithRawResponse(client, server, auth)

    async def get_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSuiteRunResponse:
        """Gets information about a Device Advisor test suite run. Requires permission to access the GetSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID for the test suite run.
            suite_run_id: Suite run ID for the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_suite_run(
                suite_definition_id, suite_run_id, request_options=request_options
            ),
        )

    async def list_suite_runs(
        self,
        *,
        suite_definition_id: str | None = None,
        suite_definition_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSuiteRunsResponse:
        """Lists runs of the specified Device Advisor test suite. You can list all runs of the test suite, or the runs
        of a specific version of the test suite. Requires permission to access the ListSuiteRuns action.

        Args:
            suite_definition_id: Lists the test suite runs of the specified test suite based on suite definition ID.
            suite_definition_version: Must be passed along with suiteDefinitionId. Lists the test suite runs of the
                specified test suite based on suite definition version.
            max_results: The maximum number of results to return at once.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ApiIotdeviceadvisorValidationException
                | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_suite_runs(
                suite_definition_id=suite_definition_id,
                suite_definition_version=suite_definition_version,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def start_suite_run(
        self,
        suite_definition_id: str,
        *,
        body: SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartSuiteRunResponse:
        """Starts a Device Advisor test suite run. Requires permission to access the StartSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; ValidationException InternalServerException ``error`` is
                ``ApiIotdeviceadvisorConflictException | ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_suite_run(
                suite_definition_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSuiterunsWithRawResponse:
        return self._with_raw_response


class SuiterunsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSuiteRunResponse, GetSuiteRunErrorBody]:
        """Gets information about a Device Advisor test suite run. Requires permission to access the GetSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID for the test suite run.
            suite_run_id: Suite run ID for the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSuiteRunResponse],
            error_mapper=get_suite_run_error_mapper,
            request_options=request_options,
        )

    def list_suite_runs(
        self,
        *,
        suite_definition_id: str | None = None,
        suite_definition_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSuiteRunsResponse, ListSuiteRunsErrorBody]:
        """Lists runs of the specified Device Advisor test suite. You can list all runs of the test suite, or the runs
        of a specific version of the test suite. Requires permission to access the ListSuiteRuns action.

        Args:
            suite_definition_id: Lists the test suite runs of the specified test suite based on suite definition ID.
            suite_definition_version: Must be passed along with suiteDefinitionId. Lists the test suite runs of the
                specified test suite based on suite definition version.
            max_results: The maximum number of results to return at once.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteRuns"),
            query_params=[
                param[str | None]("suiteDefinitionId", suite_definition_id),
                param[str | None]("suiteDefinitionVersion", suite_definition_version),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSuiteRunsResponse],
            error_mapper=list_suite_runs_error_mapper,
            request_options=request_options,
        )

    def start_suite_run(
        self,
        suite_definition_id: str,
        *,
        body: SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSuiteRunResponse, StartSuiteRunErrorBody]:
        """Starts a Device Advisor test suite run. Requires permission to access the StartSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartSuiteRunResponse],
            error_mapper=start_suite_run_error_mapper,
            request_options=request_options,
        )


class AsyncSuiterunsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_suite_run(
        self, suite_definition_id: str, suite_run_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSuiteRunResponse, GetSuiteRunErrorBody]:
        """Gets information about a Device Advisor test suite run. Requires permission to access the GetSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID for the test suite run.
            suite_run_id: Suite run ID for the test suite run.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id), param[str]("suiteRunId", suite_run_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSuiteRunResponse],
            error_mapper=get_suite_run_error_mapper,
            request_options=request_options,
        )

    async def list_suite_runs(
        self,
        *,
        suite_definition_id: str | None = None,
        suite_definition_version: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSuiteRunsResponse, ListSuiteRunsErrorBody]:
        """Lists runs of the specified Device Advisor test suite. You can list all runs of the test suite, or the runs
        of a specific version of the test suite. Requires permission to access the ListSuiteRuns action.

        Args:
            suite_definition_id: Lists the test suite runs of the specified test suite based on suite definition ID.
            suite_definition_version: Must be passed along with suiteDefinitionId. Lists the test suite runs of the
                specified test suite based on suite definition version.
            max_results: The maximum number of results to return at once.
            next_token: A token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/suiteRuns"),
            query_params=[
                param[str | None]("suiteDefinitionId", suite_definition_id),
                param[str | None]("suiteDefinitionVersion", suite_definition_version),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSuiteRunsResponse],
            error_mapper=list_suite_runs_error_mapper,
            request_options=request_options,
        )

    async def start_suite_run(
        self,
        suite_definition_id: str,
        *,
        body: SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartSuiteRunResponse, StartSuiteRunErrorBody]:
        """Starts a Device Advisor test suite run. Requires permission to access the StartSuiteRun action.

        Args:
            suite_definition_id: Suite definition ID of the test suite.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/suiteDefinitions/{suiteDefinitionId}/suiteRuns"),
            path_params=[param[str]("suiteDefinitionId", suite_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartSuiteRunResponse],
            error_mapper=start_suite_run_error_mapper,
            request_options=request_options,
        )
